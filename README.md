# Hierarchical Agent Swarm (Supervisor Worker Agent Swarm)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project demonstrates a multi-agent hierarchical swarm architecture. A single Supervisor agent receives a complex prompt, breaks it down, and delegates specific tasks to specialized Worker agents (e.g., Coder, Tester, Reviewer). After the workers complete their tasks, the Supervisor aggregates their outputs into a final cohesive response.

## Features
- **Supervisor-Worker Hierarchy:** Organizes agents into a logical management structure.
- **Dynamic Delegation:** The Supervisor autonomously decides what tasks to send to which worker.
- **Output Aggregation:** Synthesizes multiple disparate LLM outputs into a single report.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the swarm orchestrator with a complex prompt:
```bash
python src/swarm_orchestrator.py --prompt "Design a simple REST API for a Todo app, write the Python code for it, and then write unit tests."
```
