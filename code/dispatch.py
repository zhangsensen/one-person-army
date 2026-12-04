"""建一张工单。

用法：
    python dispatch.py "标题" "正文"
"""
import datetime
import sys

from db import conn


def main():
    if len(sys.argv) < 3:
        print('用法: python dispatch.py "标题" "正文"')
        sys.exit(64)

    title, body = sys.argv[1], sys.argv[2]
    now = datetime.datetime.now().isoformat(timespec="seconds")

    with conn() as c:
        cur = c.execute(
            "INSERT INTO tickets(title, body, status, created_at, updated_at) "
            "VALUES (?, ?, 'todo', ?, ?)",
            (title, body, now, now),
        )
        tid = cur.lastrowid

    print(f"已建单 #{tid}: {title}")


if __name__ == "__main__":
    main()
