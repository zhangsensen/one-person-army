# One-Person-Army（一人成军）

> **一个人怎么顶一支团队：312 行零依赖 Python 实现的个人 Agent 工单派单流水线与工程实践指南**  
> A 312-line zero-dependency Python ticketing pipeline to turn AI CLI tools into a 24/7 asynchronous team.

---

## 这是什么（定位与致谢）

受开源对话网关 **Hermes** 与开源工单系统 **[Multica](https://github.com/multica-ai/multica)** 的架构启发，本项目提炼出了一套 **最小可运行闭环（MVP）** 与 **完整工程实践指南**。

- **如果你要上生产级完整版**（多平台 IM 网关、Web 看板、Docker 多租户隔离）：请直接使用上游开源项目 **Hermes + [Multica](https://github.com/multica-ai/multica)**。
- **如果你想花 15 分钟零依赖跑通核心闭环**（理解“对话变工单”、“四段式派单协议”、“终审换模型家族”）：直接用本仓库的 312 行纯 Python 代码与模板。

**核心理念**：**对话是一次性的，工单才是可复用的。** 拉开个人 AI 产能差距的不是模型有多强，而是你有没有把“跟 AI 聊天”，变成“给 AI 派工单”。

---

## 架构一览

```text
你发一句话（手机 / 终端）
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
                notify.py 带着“证据”主动推回手机（三行结论）
```

---

## 目录结构

```text
one-person-army/
├── code/
│   ├── config.py        # 配置（AI CLI 命令、超时上限、Telegram Token）
│   ├── db.py            # SQLite 单表状态机
│   ├── dispatch.py      # 命令行一键建单
│   ├── worker.py        # 领单、拉起 CLI 执行、超时强杀、记录结果
│   ├── notify.py        # 推回 Telegram 或终端
│   ├── healthcheck.py   # 自检卡死工单、防停摆告警
│   └── run.sh           # 一键跑一轮（配合 cron 定时巡检）
├── templates/
│   └── ticket_template.md  # 四段式派单模板 & 角色定义 & 升级规则
├── guide/
│   └── 一个人怎么顶一支团队.md  # 完整实践长文（为什么 / 怎么设计 / 怎么搭 / 六级演进 / 8个失败模式）
├── LICENSE              # MIT
└── .gitignore
```

---

## 3 分钟快速开始

### 1. 环境要求
- Python 3.10+（**仅用标准库，无需 `pip install` 任何第三方包**）
- 任一支持非交互 `-p` 模式的 AI CLI（如 `claude` / `codex`）

### 2. 跑通第一个闭环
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
- **Credits**: 感谢 [Multica](https://github.com/multica-ai/multica) 与 Hermes 社区带来的架构启发。
