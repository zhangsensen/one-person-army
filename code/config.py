"""所有可调的东西都在这里。改这一个文件就够了。"""

# 用哪个 AI 跑活。换成 ["claude", "-p"] 或 ["codex", "exec"]
AI_CMD = ["claude", "-p", "--dangerously-skip-permissions"]   # 只读分析可用 ["claude", "-p"]

# 工单库
DB_PATH = "tickets.db"

# 干活的工作目录（所有改动都在这里发生）
WORK_DIR = "./work"

# 单张单最长跑多久（秒）。超时会被杀掉，不会无限跑
TICKET_TIMEOUT = 1800

# 回传内容最多保留多少字
MAX_OUTPUT = 3000

# 消息通道。留空就只打印到终端
TELEGRAM_TOKEN = ""
TELEGRAM_CHAT_ID = ""
