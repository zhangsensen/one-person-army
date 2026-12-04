<div align="center">

# One-Person-Army（一人成军）

**中文** | [English](./README_EN.md)

**一个人怎么顶一支团队：312 行零依赖 Python 实现的个人 Agent 工单派单流水线**  
*Turn your AI CLI (Claude Code / Codex) into a 24/7 asynchronous team with 312 lines of zero-dependency Python.*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](#3-分钟快速开始)
[![Inspired by Multica & Hermes](https://img.shields.io/badge/Inspired%20by-Multica%20%26%20Hermes-purple.svg)](#license--credits)

</div>

---

## 核心一览（Visual Preview）

| 4 个动作顶一支团队 | 四段式派单模板 | 4 条保命纪律 |
| :---: | :---: | :---: |
| <img src="./assets/bento_01_architecture.png" width="260" /> | <img src="./assets/bento_02_template.png" width="260" /> | <img src="./assets/bento_03_rules.png" width="260" /> |

---

## 为什么做这个项目？（核心反差）

大多数人用 AI 越用越累，是因为把 AI 当成了**聊天框**：
- **单窗口卡死**：一个任务跑 20 分钟，对话框堵死，你只能干等。
- **多窗口打架**：开 5 个窗口并行，上下文不共享，改同一个文件互相覆盖。
- **聊天记录即黑洞**：三天后想查“上次那个方案为什么否掉”，翻不到。

**对话是一次性的，工单才是可复用的。**  
真正拉开个人 AI 产能差距的不是模型有多强，而是你有没有把“跟 AI 聊天”，变成**“给 AI 派工单”**——你在睡觉时，它也能排队跑完 10 件事，早上只推三行结论和截图证据回你手机。

---

## 定位与上游致谢（不造轮子）

受开源对话网关 **Hermes** 与开源工单系统 **[Multica](https://github.com/multica-ai/multica)** 的架构启发，本项目提炼出了一套 **最小可运行闭环（MVP）** 与 **完整工程实践指南**：

| 你想要什么 | 推荐方案 |
| :--- | :--- |
| **生产级完整版**（多端 IM 网关、Web 看板、Docker 多租户隔离） | 直接部署上游开源项目：**Hermes + [Multica](https://github.com/multica-ai/multica)** |
| **15 分钟零依赖跑通核心闭环**（理解派单协议、成本路由、跨模型复核） | **直接用本仓库（312 行纯 Python + SQLite）** |

---

## 架构一览

```text
你发一句话（手机 Telegram / 终端）
   │
   ▼
统一入口 ──→ 判断“会不会堵住当前对话？”
   │              │
   │  不会堵住 ───┘ 当场做完，直接回话
   │
   └─ 会堵住 ──→ dispatch.py 写入 SQLite 工单库
                    │
                    ▼
                worker.py 拉起 AI CLI（Claude Code / Codex）异步执行 + 超时熔断
                    │
                    ▼
                notify.py 带着“证据”主动推回手机（做完没 / 证据在哪 / 副作用）
```

---

## 目录结构

```text
one-person-army/
├── assets/              # 架构与模板视觉卡片
├── code/
│   ├── config.py        # 配置（AI CLI 命令、超时上限、Telegram Token）
│   ├── db.py            # SQLite 单表状态机（todo / running / done / failed）
│   ├── dispatch.py      # 命令行一键建单
│   ├── worker.py        # 领单、拉起 CLI 执行、超时强杀、记录结果
│   ├── notify.py        # 推回 Telegram 或终端
│   ├── healthcheck.py   # 自检卡死工单、防停摆告警
│   └── run.sh           # 一键跑一轮（配合 cron 定时巡检）
├── templates/
│   └── ticket_template.md  # 四段式派单模板 & 角色定义 & 成本升级规则
├── guide/
│   └── 一个人怎么顶一支团队.md  # 完整实践长文（为什么 / 怎么设计 / 怎么搭 / 六级演进 / 8个失败模式）
├── README_EN.md         # English Documentation
├── LICENSE              # MIT
└── .gitignore
```

---

## 3 分钟快速开始

### 环境要求
- **Python 3.10+**（纯标准库，**无需 `pip install` 任何第三方包**）
- 任一支持非交互 `-p` 模式的 AI CLI（如 `claude` / `codex`）

### 跑通第一个闭环
```bash
git clone https://github.com/zhangsensen/one-person-army.git
cd one-person-army/code

# 1. 建一张工单
python3 dispatch.py "在当前目录写一个 hello.py 并运行验证"

# 2. 让后台 Worker 领单执行
python3 worker.py

# 3. 查看执行结果与回执
python3 notify.py
```

如需接上手机远程派单（Telegram）与 `cron` 定时巡检，详见完整指南：[guide/一个人怎么顶一支团队.md](./guide/一个人怎么顶一支团队.md)。

---

## 必须死守的 4 条运营纪律

1. **四段式派单（执行的 Agent 看不到聊天记录）**：每张单写清 `要做什么 / 要交什么 / 已知事实 / 边界（只改什么+超时上限）`。
2. **终审换模型家族**：A 模型做的活，必须由另一家厂商的模型复核，避免同源确认偏误。
3. **只在页面上验收**：接口 200 + 单测全绿不代表页面能用，以真实界面与截图为证。
4. **休息时间不发消息**：非工作时间静默存草稿，防止工具变成半夜骚扰源。

---

## License & Credits

- **License**: [MIT](./LICENSE)
- **Credits**: 感谢 **[Multica](https://github.com/multica-ai/multica)** 与 **Hermes** 开源社区带来的架构启发。
