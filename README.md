# Supervisor Worker Agent Swarm: Multi Agent Orchestration in Python

A small Python experiment in the supervisor worker pattern. One supervisor model call splits a goal into three tasks for Coder, Tester and Reviewer workers, the workers run in parallel threads, and their outputs are printed as a collected report.

Full write-up: https://muhammadrauf.com/supervisor-worker-agent-swarm-python/

## Scope, read first

The workers never see each other output, and the supervisor never reads the results, so there is no synthesis step: the final report is the three worker outputs printed in finish order. Coding, testing and reviewing run in parallel even though they depend on each other, so the Tester tests imagined code and the Reviewer reviews the plan. When the package or API key is missing, or decomposition fails to parse, a hardcoded fallback plan runs silently and the report still prints with exit zero. Empty goals are accepted. A valid JSON plan in the wrong shape can crash the main loop, and duplicate worker names lose output because results are keyed by name. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- Supervisor decomposition of a goal into exactly three worker tasks as JSON
- Parallel worker execution with a three thread pool and per worker progress lines
- Silent fallback plan when decomposition output cannot be parsed
- Collected worker report with worker exceptions stored as error text
- Command line interface with a required prompt flag

## Installation

```bash
git clone https://github.com/muhammadrauf786/Supervisor-Worker-Agent-Swarm.git
cd Supervisor-Worker-Agent-Swarm
pip install -r requirements.txt
python src/swarm_orchestrator.py --prompt "Design a simple REST API for a Todo app, write the Python code for it, and then write unit tests."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found a silent fallback plan with mocked worker output and exit zero when the package was absent, an empty goal accepted, a missing prompt flag rejected with exit two, report order varying between runs, and with fake supervisor replies a dictionary plan and a list of strings crashing the breakdown printer, a task missing its text accepted until dispatch, duplicate worker names accepted with output loss, and an empty plan accepted.

## Limitations

- No synthesis: supervisor never reads worker outputs, report is printing in finish order
- Dependent work runs in parallel, workers share no state, tools, files or memory
- Silent fallback plan hides decomposition failure, mocks and errors exit zero
- Plan shape is not validated, wrong shapes crash, duplicate names lose output
- Exactly three fixed workers, specialisation is only a system prompt sentence
- Hardcoded dated model, unpinned dependency, no timeout, retry, or temperature setting
- One import test only, no fake reply tests

## Contributing

See CONTRIBUTING.md. Plan validation, dependency ordering, and synthesis changes need fake reply tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
