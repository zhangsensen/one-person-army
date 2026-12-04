"""把跑完的工单结果发出去。

用法：
    python notify.py

没配 Telegram 就打印到终端，方便先看效果。
"""
import json
import urllib.request

from config import MAX_OUTPUT, TELEGRAM_CHAT_ID, TELEGRAM_TOKEN
from db import conn


def send(text):
    """发一条消息。返回是否成功。"""
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("[没配通道，打印到终端]")
        print(text)
        return True

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = json.dumps(
        {"chat_id": TELEGRAM_CHAT_ID, "text": text[:MAX_OUTPUT]}
    ).encode()
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status == 200
    except Exception as e:  # 网络、token 错、chat_id 错都落这里
        print(f"[发送失败] {type(e).__name__}: {e}")
        return False


def pending():
    with conn() as c:
        return c.execute(
            "SELECT id, title, status, result FROM tickets "
            "WHERE status IN ('done', 'failed') AND notified = 0 ORDER BY id"
        ).fetchall()


def mark(tid):
    with conn() as c:
        c.execute("UPDATE tickets SET notified = 1 WHERE id = ?", (tid,))


def main():
    rows = pending()
    if not rows:
        print("没有要发的")
        return

    for tid, title, status, result in rows:
        text = f"#{tid} {title}\n状态：{status}\n\n{result or '(空)'}"
        if send(text):
            mark(tid)
            print(f"已发 #{tid}")


if __name__ == "__main__":
    main()
