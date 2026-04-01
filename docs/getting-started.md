# Getting Started with OpenClaw

This guide walks you through setting up OpenClaw from scratch — from cloning the repo to having a live AI assistant running on WhatsApp, Discord, or Telegram.

---

## Prerequisites

Before you begin, make sure you have:

- **Python 3.10 or higher** — [Download](https://python.org)
- **A messaging platform token** — at least one of:
  - Discord bot token
  - Telegram bot token
  - WhatsApp (via Node.js bridge — see below)
- **An LLM backend** — at least one of:
  - [Ollama](https://ollama.ai) running locally (free, no API key)
  - Anthropic API key
  - Moonshot (Kimi K2.5) API key

---

## Step 1 — Clone and Install

```bash
git clone https://github.com/teeeteee23/openclaw.git
cd openclaw
pip install -r requirements.txt
```

---

## Step 2 — Configure .env

```bash
cp .env.example .env
```

Open `.env` in any text editor and fill in your values. At minimum you need:

1. `MODEL_PROVIDER` — set to `ollama`, `anthropic`, or `kimi`
2. The corresponding API key (if not using Ollama)
3. At least one platform token (`DISCORD_TOKEN` or `TELEGRAM_TOKEN`)

---

## Step 3 — Customize Your Workspace

The `workspace/` folder contains three markdown files that define your agent's personality:

| File | Purpose |
|------|---------|
| `IDENTITY.md` | Agent name, role, backstory |
| `SOUL.md` | Values, communication style, rules |
| `USER.md` | Information about you and your preferences |

Edit these files like plain notes — no special syntax required.

---

## Step 4 — Run OpenClaw

**Windows:**
```
start.bat
```

**Linux / Mac:**
```bash
python main.py
```

**Docker:**
```bash
docker-compose up -d
```

---

## Step 5 — Test It

**Discord:** Mention your bot in a server or DM it directly.

**Telegram:** Open a DM with your bot and type `/start`.

**WhatsApp:** See `integrations/whatsapp/README.md` for the bridge setup.

---

## Switching Models

Change `MODEL_PROVIDER` in `.env` and restart. No code changes needed.

```env
# Use Anthropic Claude
MODEL_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-...

# Use Kimi K2.5
MODEL_PROVIDER=kimi
MOONSHOT_API_KEY=sk-...

# Use local Ollama (default)
MODEL_PROVIDER=ollama
OLLAMA_MODEL=llama3
```

---

## Adding Custom Skills

Create a Python file in `/skills/`:

```python
from src.skills.engine import BaseSkill

class MySkill(BaseSkill):
    name = "my_skill"
    description = "Does something useful"
    triggers = ["do the thing", "trigger phrase"]

    def run(self, input: str) -> str:
        return "Skill result here"
```

OpenClaw auto-loads it on next start.

---

## Auto-Start on Boot

**Windows:** Run `scripts/install_windows_task.bat` as Administrator.

**Linux VPS:** Run `scripts/deploy_vps.sh` then `sudo systemctl start openclaw`.

---

## Troubleshooting

**"Ollama not running"** — Start Ollama first: `ollama serve`

**"No integrations configured"** — Make sure at least one token is set in `.env`

**Discord bot not responding** — Check bot has `MESSAGE_CONTENT` intent enabled in the Discord developer portal

**Telegram not starting** — Verify your token with [@BotFather](https://t.me/BotFather)
