"""检查有没有单卡住。卡住就发告警。

用法：
    python3 healthcheck.py
建议 cron 每小时跑一次。
"""
import datetime

from config import TICKET_TIMEOUT
from db import conn
from notify import send


def main():
    now = datetime.datetime.now()
    stuck = []

    with conn() as c:
        rows = c.execute(
            "SELECT id, title, status, updated_at FROM tickets "
            "WHERE status IN ('todo', 'running')"
        ).fetchall()

    for tid, title, status, updated in rows:
        try:
            t = datetime.datetime.fromisoformat(updated)
        except (TypeError, ValueError):
            continue
        age = (now - t).total_seconds()
        limit = TICKET_TIMEOUT if status == "running" else 3600
        if age > limit:
            stuck.append((tid, title, status, int(age / 60)))

    if stuck:
        lines = ["⚠️ 有单卡住了："]
        for tid, title, status, mins in stuck:
            lines.append(f"#{tid} [{status}] 卡了 {mins} 分钟：{title}")
        send("\n".join(lines))
        print(f"发现 {len(stuck)} 张卡住的单，已告警")
    else:
        print("一切正常")


if __name__ == "__main__":
    main()
