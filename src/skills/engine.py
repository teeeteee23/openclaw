"""
SkillsEngine — loads and runs pluggable skills.
Drop any Python file with a class into /skills/ and it auto-loads.
"""

import os
import importlib.util
from pathlib import Path
from typing import Optional, List


class BaseSkill:
    name: str = ""
    description: str = ""
    triggers: List[str] = []  # Keywords that trigger this skill

    def run(self, input: str) -> str:
        raise NotImplementedError


class SkillsEngine:
    def __init__(self, skills_dir: str = "skills"):
        self.skills: List[BaseSkill] = []
        self._load_builtin()
        self._load_custom(skills_dir)
        print(f"[OpenClaw Skills] Loaded {len(self.skills)} skill(s)")

    def _load_builtin(self):
        from skills.builtin.web_search import WebSearchSkill
        from skills.builtin.datetime_skill import DateTimeSkill
        from skills.builtin.calculator import CalculatorSkill
        from skills.builtin.weather import WeatherSkill
        self.skills.extend([
            WebSearchSkill(),
            DateTimeSkill(),
            CalculatorSkill(),
            WeatherSkill(),
        ])

    def _load_custom(self, skills_dir: str):
        path = Path(skills_dir)
        if not path.exists():
            return
        for file in path.glob("*.py"):
            if file.name.startswith("_"):
                continue
            try:
                spec = importlib.util.spec_from_file_location(file.stem, file)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                for attr in dir(mod):
                    cls = getattr(mod, attr)
                    if isinstance(cls, type) and issubclass(cls, BaseSkill) and cls is not BaseSkill:
                        self.skills.append(cls())
                        print(f"[OpenClaw Skills] Loaded custom skill: {cls.name}")
            except Exception as e:
                print(f"[OpenClaw Skills] Failed to load {file.name}: {e}")

    def maybe_run(self, message: str) -> Optional[str]:
        """Check if any skill is triggered by the message and run it."""
        lower = message.lower()
        for skill in self.skills:
            if any(trigger in lower for trigger in skill.triggers):
                try:
                    return skill.run(message)
                except Exception as e:
                    return f"Skill '{skill.name}' error: {e}"
        return None

    def all(self) -> List[BaseSkill]:
        return self.skills
