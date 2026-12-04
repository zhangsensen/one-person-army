"""工单库。就一张表。"""
import sqlite3

from config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS tickets (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    body       TEXT NOT NULL,
    status     TEXT NOT NULL DEFAULT 'todo',   -- todo / running / done / failed
    result     TEXT,
    notified   INTEGER NOT NULL DEFAULT 0,     -- 结果发出去了没
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""


def conn():
    c = sqlite3.connect(DB_PATH)
    c.executescript(SCHEMA)
    return c
