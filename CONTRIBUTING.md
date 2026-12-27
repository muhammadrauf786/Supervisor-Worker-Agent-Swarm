# Contributing

Thanks for your interest in Supervisor Worker Agent Swarm.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for plan validation, ordering, or synthesis changes.
- Validate plan shape before dispatch: list of objects with worker and task.
- Respect dependencies: dependent workers receive earlier outputs.
- Add tests with fake supervisor replies: wrong shapes, duplicates, empty plan, failures.
- Use synthetic goals only. Never commit API keys.
