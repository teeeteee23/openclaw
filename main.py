"""
OpenClaw — Main Entry Point
Starts all enabled integrations and the core agent runtime.
"""

import asyncio
import os
import sys
from dotenv import load_dotenv
from src.agents.runtime import AgentRuntime
from src.scheduler import TaskScheduler
from src.memory.store import MemoryStore
from integrations.discord.bot import DiscordBot
from integrations.telegram.bot import TelegramBot

load_dotenv()

BANNER = """
╔═══════════════════════════════════╗
║         🦾  O P E N C L A W       ║
║   Self-hosted AI Agent Platform   ║
╚═══════════════════════════════════╝
"""


async def main():
    print(BANNER)

    # Load workspace files
    workspace_path = os.path.expanduser(
        os.getenv("WORKSPACE_PATH", "~/.openclaw/workspace")
    )

    # Initialize core components
    memory = MemoryStore(db_path=os.path.join(workspace_path, "memory.db"))
    runtime = AgentRuntime(workspace_path=workspace_path, memory=memory)
    scheduler = TaskScheduler(runtime=runtime)

    print(f"[OpenClaw] Model provider: {os.getenv('MODEL_PROVIDER', 'ollama')}")
    print(f"[OpenClaw] Workspace: {workspace_path}")

    tasks = []

    # Discord
    if os.getenv("DISCORD_TOKEN"):
        print("[OpenClaw] Starting Discord integration...")
        discord_bot = DiscordBot(runtime=runtime)
        tasks.append(discord_bot.start())

    # Telegram
    if os.getenv("TELEGRAM_TOKEN"):
        print("[OpenClaw] Starting Telegram integration...")
        telegram_bot = TelegramBot(runtime=runtime)
        tasks.append(telegram_bot.start())

    # Scheduler
    tasks.append(scheduler.run())

    if not tasks:
        print("[OpenClaw] ⚠️  No integrations configured.")
        print("           Add tokens to your .env file.")
        print("           See .env.example for reference.")
        sys.exit(0)

    print(f"[OpenClaw] ✅ Running {len(tasks)} integration(s). Press Ctrl+C to stop.\n")

    await asyncio.gather(*tasks)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[OpenClaw] Shutting down. Goodbye.")
