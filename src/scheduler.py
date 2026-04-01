"""
TaskScheduler — cron-style automated jobs.
Define recurring tasks that OpenClaw runs automatically (e.g. daily digest, reminders).
"""

import asyncio
import os
from datetime import datetime
from typing import List, Dict, Callable


class ScheduledTask:
    def __init__(self, name: str, interval_seconds: int, coro_fn: Callable):
        self.name = name
        self.interval = interval_seconds
        self.fn = coro_fn
        self.last_run = None

    async def run_loop(self):
        while True:
            await asyncio.sleep(self.interval)
            try:
                print(f"[Scheduler] Running task: {self.name}")
                await self.fn()
                self.last_run = datetime.utcnow()
            except Exception as e:
                print(f"[Scheduler] Task '{self.name}' failed: {e}")


class TaskScheduler:
    def __init__(self, runtime):
        self.runtime = runtime
        self.tasks: List[ScheduledTask] = self._load_default_tasks()

    def _load_default_tasks(self) -> List[ScheduledTask]:
        tasks = []

        # Daily digest — sends a morning summary if DIGEST_USER_ID is set
        digest_user = os.getenv("DIGEST_USER_ID")
        digest_platform = os.getenv("DIGEST_PLATFORM", "telegram")
        if digest_user:
            async def daily_digest():
                response = await self.runtime.respond(
                    user_id=digest_user,
                    message="Give me a brief morning briefing — today's date, any reminders, and a motivational thought.",
                    platform=digest_platform,
                )
                print(f"[Scheduler] Digest ready for {digest_user}: {response[:80]}...")

            tasks.append(ScheduledTask(
                name="daily_digest",
                interval_seconds=86400,  # every 24 hours
                coro_fn=daily_digest,
            ))

        # Memory health check every hour
        async def memory_check():
            stats = self.runtime.memory.stats()
            print(f"[Scheduler] Memory stats: {stats}")

        tasks.append(ScheduledTask(
            name="memory_health",
            interval_seconds=3600,
            coro_fn=memory_check,
        ))

        return tasks

    async def run(self):
        if not self.tasks:
            return
        print(f"[OpenClaw Scheduler] {len(self.tasks)} task(s) scheduled.")
        await asyncio.gather(*(t.run_loop() for t in self.tasks))
