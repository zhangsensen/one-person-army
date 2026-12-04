<div align="center">

# One-Person-Army

[中文](./README.md) | **English**

**Turn your AI CLI (Claude Code / Codex) into a 24/7 asynchronous team with 312 lines of zero-dependency Python.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](#quick-start-3-minutes)
[![Inspired by Multica & Hermes](https://img.shields.io/badge/Inspired%20by-Multica%20%26%20Hermes-purple.svg)](#license--credits)

</div>

---

## Why This Exists

Most people hit a wall with AI coding assistants because they treat them like **chatbots**:
- **Blocked conversations**: One 20-minute task freezes your chat window.
- **Conflicting multi-window edits**: Five open windows overwrite the same files with zero shared context.
- **Ephemeral chat logs**: Three days later, you cannot trace why a decision was rejected.

**Chat is ephemeral. Tickets are reusable.**  
Instead of waiting for a stronger model, turn "chatting with AI" into **"dispatching tickets to AI"**—queue 10 tasks before bed and wake up to 3-line summaries with commit hashes and screenshot proofs on your phone.

---

## Upstream Credits & Positioning

Inspired by the architecture of **Hermes** and **[Multica](https://github.com/multica-ai/multica)**, this repo provides a **312-line zero-dependency MVP** and field-tested operational rules:

| What You Need | Recommended Path |
| :--- | :--- |
| **Production-grade full stack** (IM gateways, Web UI, Docker isolation) | Deploy upstream: **Hermes + [Multica](https://github.com/multica-ai/multica)** |
| **15-minute zero-dependency MVP** (ticketing pipeline, cost routing, cross-model verification) | **Use this repo (312 lines of Python + SQLite)** |

---

## Architecture

```text
Your Message (Telegram / Terminal)
   │
   ▼
Single Entry ──→ "Will this block the current chat?"
   │                  │
   │  No ─────────────┘ Answer immediately
   │
   └─ Yes ──→ dispatch.py writes ticket to SQLite
                 │
                 ▼
             worker.py invokes AI CLI (Claude Code / Codex) with hard timeout
                 │
                 ▼
             notify.py pushes 3-line proof back to your phone
```

---

## Quick Start (3 Minutes)

### Prerequisites
- **Python 3.10+** (Standard library only — **zero `pip install` required**)
- Any AI CLI supporting non-interactive `-p` mode (e.g. `claude`, `codex`)

### Run Your First Loop
```bash
git clone https://github.com/zhangsensen/one-person-army.git
cd one-person-army/code

# 1. Dispatch a ticket
python3 dispatch.py "Create hello.py in the current directory and run it"

# 2. Execute via background worker
python3 worker.py

# 3. Check result & notification
python3 notify.py
```

For Telegram mobile dispatch and `cron` scheduling, see the full guide (in Chinese): [guide/一个人怎么顶一支团队.md](./guide/一个人怎么顶一支团队.md).

---

## 4 Non-Negotiable Operational Rules

1. **4-Part Ticket Protocol**: Executing agents cannot see your chat history. Always include `Raw Request / Deliverables / Verified Facts / Boundaries (allowed files + timeout)`.
2. **Cross-Model Final Review**: Never let the same model family verify its own work; route final review to a different vendor to avoid confirmation bias.
3. **Verify in the UI**: `200 OK` + passing unit tests do not guarantee a working UI. Verify on the actual rendered page with screenshots.
4. **Quiet Hours**: Suppress notifications outside working hours so your agent team never becomes a midnight pager.

---

## License & Credits

- **License**: [MIT](./LICENSE)
- **Credits**: Inspired by **[Multica](https://github.com/multica-ai/multica)** and the **Hermes** community.
