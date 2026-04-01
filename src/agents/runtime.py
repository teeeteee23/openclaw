"""
AgentRuntime — Core orchestrator.
Loads workspace files, selects model provider, runs skills, manages conversation flow.
"""

import os
from pathlib import Path
from src.models.provider import get_provider
from src.memory.store import MemoryStore
from src.skills.engine import SkillsEngine


class AgentRuntime:
    def __init__(self, workspace_path: str, memory: MemoryStore):
        self.workspace_path = Path(workspace_path)
        self.memory = memory
        self.provider = get_provider()
        self.skills = SkillsEngine()
        self._system_prompt = self._build_system_prompt()

    def _build_system_prompt(self) -> str:
        """Build system prompt from workspace markdown files."""
        parts = []

        for filename in ["IDENTITY.md", "SOUL.md", "USER.md"]:
            filepath = self.workspace_path / filename
            if filepath.exists():
                content = filepath.read_text(encoding="utf-8").strip()
                parts.append(f"## {filename.replace('.md', '')}\n{content}")

        if not parts:
            return "You are a helpful AI assistant."

        skills_list = "\n".join(
            f"- `{s.name}`: {s.description}" for s in self.skills.all()
        )
        parts.append(f"## Available Skills\n{skills_list}")

        return "\n\n".join(parts)

    async def respond(
        self,
        user_id: str,
        message: str,
        platform: str = "unknown",
        username: str = "User",
    ) -> str:
        """
        Process a message and return a response.
        Handles memory, skill detection, and LLM call.
        """
        # Load conversation history
        history = self.memory.get_history(user_id, limit=20)

        # Check if message triggers a skill
        skill_result = self.skills.maybe_run(message)
        if skill_result:
            skill_context = f"[Skill result: {skill_result}]\n\nUser asked: {message}"
            message_with_context = skill_context
        else:
            message_with_context = message

        # Build messages list
        messages = history + [{"role": "user", "content": message_with_context}]

        # Call LLM
        response = await self.provider.chat(
            system=self._system_prompt,
            messages=messages,
        )

        # Save to memory
        self.memory.save(user_id, "user", message)
        self.memory.save(user_id, "assistant", response)

        return response

    def reload_workspace(self):
        """Hot-reload workspace files without restarting."""
        self._system_prompt = self._build_system_prompt()
        print("[OpenClaw] Workspace reloaded.")
