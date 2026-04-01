"""Built-in skill: current date and time."""

from datetime import datetime
from src.skills.engine import BaseSkill


class DateTimeSkill(BaseSkill):
    name = "datetime"
    description = "Returns the current date and time"
    triggers = ["what time", "what date", "current time", "today's date", "what day"]

    def run(self, input: str) -> str:
        now = datetime.now()
        return f"Current date and time: {now.strftime('%A, %d %B %Y — %I:%M %p')}"
