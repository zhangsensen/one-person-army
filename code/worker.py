"""取一张待办单，交给 AI 跑，把结果写回去。

用法：
    python3 worker.py          跑一张就退出
    python3 worker.py --loop   一直跑（每 30 秒看一次）
"""
import datetime
import os
import subprocess
import sys
import time

from config import AI_CMD, MAX_OUTPUT, TICKET_TIMEOUT, WORK_DIR
from db import conn

PROMPT = """你是一个执行者。你只能看到下面这一张工单，看不到别的上下文。

## 任务
{title}

## 正文
{body}

## 交付要求
做完后按这个格式给结论，不要写别的：
- 做完了没：
- 证据在哪：
- 有什么副作用：

如果做不到，直接说卡在哪一步。
"""


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def check_scope():
    """列出 work 目录里所有文件。用来对比改前改后。"""
    result = set()
    for root, _, files in os.walk(WORK_DIR):
        for f in files:
            if f.endswith((".py", ".js", ".ts", ".md", ".json", ".yaml", ".yml")):
                result.add(os.path.relpath(os.path.join(root, f), WORK_DIR))
    return result


def take_one():
    """原子地取一张 todo 单并标成 running。没有就返回 None。"""
    with conn() as c:
        row = c.execute(
            "SELECT id, title, body FROM tickets WHERE status = 'todo' ORDER BY id LIMIT 1"
        ).fetchone()
        if not row:
            return None
        c.execute(
            "UPDATE tickets SET status = 'running', updated_at = ? WHERE id = ?",
            (now(), row[0]),
        )
    return row


def run_ai(prompt):
    """调一次 AI。返回 (退出码, 输出)。"""
    os.makedirs(WORK_DIR, exist_ok=True)
    try:
        p = subprocess.run(
            AI_CMD + [prompt],
            cwd=WORK_DIR,
            capture_output=True,
            text=True,
            timeout=TICKET_TIMEOUT,
        )
        out = p.stdout or ""
        if p.stderr:
            out += "\n[stderr]\n" + p.stderr
        return p.returncode, out.strip()
    except subprocess.TimeoutExpired:
        return 124, f"[超时] 超过 {TICKET_TIMEOUT} 秒没跑完，已停止。"
    except FileNotFoundError:
        return 127, f"[找不到命令] {AI_CMD[0]} 不在 PATH 里，检查 config.py"


def finish(tid, status, result):
    with conn() as c:
        c.execute(
            "UPDATE tickets SET status = ?, result = ?, updated_at = ? WHERE id = ?",
            (status, result[:MAX_OUTPUT], now(), tid),
        )


def once():
    """处理一张单。处理了返回 True。"""
    row = take_one()
    if not row:
        return False

    tid, title, body = row
    before = check_scope()

    print(f"[{now()}] 开始跑 #{tid} {title}")
    code, out = run_ai(PROMPT.format(title=title, body=body))

    changed = check_scope() - before
    if changed:
        listing = "\n".join(f"- {f}" for f in sorted(changed))
        out += f"\n\n[本次改动] {len(changed)} 个文件：\n{listing}"

    status = "done" if code == 0 else "failed"
    finish(tid, status, out)

    print(f"[{now()}] #{tid} {status}（退出码 {code}）")
    return True


if __name__ == "__main__":
    if "--loop" in sys.argv:
        print("worker 已启动，每 30 秒看一次队列。Ctrl+C 退出。")
        while True:
            try:
                if not once():
                    time.sleep(30)
            except KeyboardInterrupt:
                print("\n已退出")
                break
    else:
        if not once():
            print("没有待处理的单")
