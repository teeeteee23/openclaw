# Skills System

Skills extend what OpenClaw can do beyond just LLM responses. When a user's message matches a skill's trigger phrases, the skill runs first and its result is injected into the LLM context.

---

## Built-in Skills

| Skill | Triggers | Description |
|-------|----------|-------------|
| `web_search` | "search for", "look up", "find out" | DuckDuckGo search, no API key |
| `datetime` | "what time", "what date", "today's date" | Current date and time |
| `calculator` | "calculate", "compute", "what is 2+2" | Safe math evaluation |
| `weather` | "weather in", "temperature in" | Current weather via wttr.in |

---

## Writing a Custom Skill

Create a `.py` file in the `/skills/` directory:

```python
from src.skills.engine import BaseSkill

class MySkill(BaseSkill):
    name = "my_skill"                        # Unique identifier
    description = "One-line description"     # Shown in agent's system prompt
    triggers = ["trigger phrase", "keyword"] # What activates this skill

    def run(self, input: str) -> str:
        # Your logic here
        return "Result string"
```

Rules:
- Return an empty string `""` to skip (lets the LLM handle it instead)
- Keep `run()` fast — it blocks the response
- For async work, run it in a thread using `concurrent.futures`

---

## Example Skills

See `/skills/examples/` for ready-to-use examples:

- `urdu_transcription.py` — Transcribe Urdu audio via Whisper
- `news_digest.py` — Fetch top headlines from BBC RSS

---

## Skill Priority

Skills are checked in load order. The first match wins. Built-in skills are loaded before custom ones.

To override a built-in skill, give your custom skill the same `name`.
