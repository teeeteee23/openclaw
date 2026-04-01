# Contributing to OpenClaw

Thanks for your interest in contributing! Here's how to get involved.

## Ways to Contribute

- **Bug reports** — Open an issue with steps to reproduce
- **Feature requests** — Open an issue describing the use case
- **New skills** — Submit a PR adding a skill to `/skills/examples/`
- **New integrations** — Instagram DMs, Slack, SMS, etc.
- **Documentation** — Improve or translate the docs

## Development Setup

```bash
git clone https://github.com/teeeteee23/openclaw.git
cd openclaw
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
```

## Submitting a PR

1. Fork the repo
2. Create a branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Test locally
5. Push and open a PR with a clear description

## Skill Contributions

The easiest way to contribute is to add a new skill. See `docs/skills.md` for the format. Good candidates:
- Currency conversion
- Language translation
- Calendar/reminder integration
- Sports scores
- Stock prices

## Code Style

- Python: PEP 8, type hints preferred
- Keep files focused — one class per file where possible
- Add a docstring to every class and public method
