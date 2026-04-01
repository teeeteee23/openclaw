# 🦾 OpenClaw

> A self-hosted, 24/7 AI agent platform. Connect any LLM to WhatsApp, Discord, and Telegram — running entirely on your own machine or VPS.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20Docker-lightgrey)
![Models](https://img.shields.io/badge/models-Anthropic%20%7C%20Kimi%20K2%20%7C%20Ollama-orange)

---

## What is OpenClaw?

OpenClaw is an open-source AI agent runtime that lets you deploy persistent, always-on AI assistants across messaging platforms. It runs on your Windows PC, a Linux VPS, or inside Docker — and connects to any LLM backend you choose.

Built by a developer tired of paying for SaaS automation tools that lock you in, go down, and read your data.

**No vendor lock-in. No monthly SaaS fees. Your data stays on your server.**

---

## Features

- 🤖 **Multi-platform messaging** — WhatsApp, Discord, Telegram from one codebase
- 🧠 **Multi-model support** — Anthropic Claude, Kimi K2.5 (Moonshot AI), local Ollama models
- 💾 **Persistent memory** — agents remember context across conversations
- ⏰ **Task scheduler** — cron-style automated jobs (daily reports, reminders, digests)
- 🧩 **Skills system** — plug-in custom skills (web search, code execution, file ops)
- 📂 **Workspace files** — define agent identity, soul, and user context via markdown files
- 🐳 **Docker ready** — one-command VPS deployment
- 🔄 **Self-healing** — auto-restarts on crash via Windows Task Scheduler or systemd

---

## Architecture

```
OpenClaw
├── Core Agent Runtime       ← Orchestrates LLM calls, memory, skills
├── Model Providers          ← Anthropic, Kimi K2.5, Ollama (local)
├── Integrations
│   ├── WhatsApp             ← via whatsapp-web.js bridge
│   ├── Discord              ← via discord.py
│   └── Telegram             ← via python-telegram-bot
├── Skills Engine            ← Pluggable skill modules
├── Memory System            ← Per-user conversation history
├── Scheduler                ← Cron-based automated tasks
└── Workspace                ← SOUL.md, IDENTITY.md, USER.md
```

---

## Quick Start

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.ai) (for local models) OR API keys for Anthropic/Kimi
- Node.js 18+ (for WhatsApp bridge)

### 1. Clone & Install

```bash
git clone https://github.com/teeeteee23/openclaw.git
cd openclaw
pip install -r requirements.txt
```

### 2. Configure

```bash
cp .env.example .env
# Edit .env with your API keys and tokens
```

### 3. Set Up Your Workspace

Edit the files in `/workspace/`:
- `SOUL.md` — Agent personality and core values
- `IDENTITY.md` — Who the agent is, its name, role
- `USER.md` — Information about you / your use case

### 4. Run

```bash
# Windows
start.bat

# Linux / Mac
python main.py

# Docker
docker-compose up -d
```

---

## Model Providers

OpenClaw supports multiple LLM backends. Switch between them in `.env` with no code changes.

| Provider | Models | Setup |
|----------|--------|-------|
| **Anthropic** | Claude Sonnet, Claude Opus | `ANTHROPIC_API_KEY` |
| **Kimi K2.5** (Moonshot AI) | moonshot-v1-8k, moonshot-v1-32k | `MOONSHOT_API_KEY` |
| **Ollama** (local) | Llama3, Mistral, DeepSeek, any | No API key needed |

---

## Integrations

### WhatsApp
Responds to messages in personal chats and groups. Uses a local browser session — no third-party API needed.

### Discord
Full bot with slash commands, message responses, channel-specific agents.

### Telegram
Responds to direct messages and group mentions. Supports file uploads.

---

## Skills System

Skills extend what OpenClaw can do. Drop a Python file into `/skills/` and it's automatically loaded.

Built-in skills:
- `web_search` — DuckDuckGo search
- `calculator` — Math evaluation
- `datetime` — Current time/date awareness
- `file_ops` — Read/write files on the server
- `weather` — Weather lookup

Example custom skill:

```python
# skills/my_skill.py
class MySkill:
    name = "my_skill"
    description = "Does something useful"

    def run(self, input: str) -> str:
        return f"Result: {input}"
```

---

## Workspace Files

OpenClaw reads three markdown files to give your agent its personality and context:

**`workspace/SOUL.md`** — Core values, communication style, what it should/shouldn't do

**`workspace/IDENTITY.md`** — Agent name, role, backstory

**`workspace/USER.md`** — Who you are, your preferences, your projects

These are plain markdown — just edit them like notes.

---

## Docker Deployment (VPS)

```bash
# Copy to your VPS
scp -r openclaw/ user@your-vps:/opt/openclaw

# On the VPS
cd /opt/openclaw
cp .env.example .env
nano .env  # Add your keys
docker-compose up -d
```

---

## Windows Setup (Task Scheduler)

Run `scripts/install_windows_task.bat` as Administrator to register OpenClaw as a startup task that auto-restarts on crash.

---

## Roadmap

- [ ] Web dashboard (Flask UI to monitor agents)
- [ ] Voice message transcription (Whisper)
- [ ] Multi-agent orchestration
- [ ] Plugin marketplace (ClawHub)
- [ ] Instagram DM integration

---

## Contributing

PRs welcome. If you find this useful, a ⭐ helps other developers discover it.

---

## License

MIT — use it, fork it, build on it.
