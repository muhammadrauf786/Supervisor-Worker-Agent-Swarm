# Product Requirements Document (PRD)

**Project Title:** Hierarchical Agent Swarm (Supervisor Worker Agent Swarm)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Advanced AI Developers.

## 1. Executive Summary & Objective
The Hierarchical Agent Swarm demonstrates a parent-child agent architecture. A single "Supervisor" agent receives a complex user prompt, decomposes it into multiple parallel tasks, and dispatches those tasks to specialized "Worker" agents (e.g., a Coder, a Tester, a Reviewer). The supervisor then aggregates the workers' outputs into a final cohesive response.

## 2. Core Features & Capabilities
- **Supervisor Routing:** Decomposes a top-level goal and assigns tasks to specific worker personas.
- **Parallel/Sequential Workers:** Orchestrates multiple distinct LLM calls (mocked as distinct workers) to handle sub-tasks.
- **Aggregation:** Combines outputs from all workers into a final summarized report.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Supervisor_Worker_Agent_Swarm/
├── Supervisor_Worker_Agent_Swarm_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── swarm_orchestrator.py
└── tests/
    └── test_swarm_orchestrator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Multi-Agent Swarm Framework.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Supervisor Worker Swarm`.
  - **Commit 2:** Message: `Implement Supervisor delegation logic`.
  - **Commit 3:** Message: `Add Worker execution and output aggregation`.

## 5. Security & Edge Cases
- **Token Budgeting:** Since this architecture involves multiple LLM calls per user request, implement strict `max_tokens` limits on both the supervisor and workers to prevent runaway API costs.
