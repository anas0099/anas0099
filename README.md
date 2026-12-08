## Hi, I'm Anas

I build evaluations and security tests for **AI coding agents**.

Most of my work sits where three things meet: agent benchmarks, LLM-as-judge grading, and application security. I design tasks that frontier models actually fail, write the hidden tests and rubrics that grade them fairly, and harden those tasks so they can't be gamed. I also look at the other side: how agents get tricked by untrusted input, and whether they can find and fix real security bugs.

### What I work on

- **Coding-agent evaluation**: repo-level tasks in sandboxes, hidden tests, pass@k, multi-run difficulty calibration across model families
- **Benchmark integrity**: catching leaked answers, reward hacks, unstated requirements and broken oracles before a task ships
- **AI security**: indirect prompt injection against tool-using agents, and benchmarks for access-control bugs (OWASP A01)
- **Rubric and grader design**: deterministic checks first, structured LLM judges where judgment is needed
- **Agent observability**: turning session transcripts into latency, tool-failure, loop and cost metrics

### Featured projects

| Project | What it does |
| --- | --- |
| [coding-agent-eval](https://github.com/anas0099/coding-agent-eval) | Runs coding agents on repo-level tasks in local or Docker sandboxes, grades with hidden tests, reports pass@k, k-of-n, turns and cost |
| [agent-task-lint](https://github.com/anas0099/agent-task-lint) | Linter and verifier for agent benchmark tasks: leakage, reward hacking, unstated requirements, oracle and null-agent checks, SARIF output |
| [vulnbench-auth](https://github.com/anas0099/vulnbench-auth) | Measures whether AI agents can find and correctly fix broken access control in a multi-tenant API, with exploit tests plus regression tests |
| [prompt-injection-lab](https://github.com/anas0099/prompt-injection-lab) | Test bench for indirect prompt injection against coding agents: attack success vs utility, and how much each defense really helps |
| [agent-trace-analytics](https://github.com/anas0099/agent-trace-analytics) | Turns coding-agent session logs into numbers: latency, tool usage, failures, loops, tokens and cost |

### Tools I use every day

- **Languages:** Python, TypeScript, JavaScript (Node.js), Java
- **Testing and quality:** pytest, Jest, mypy, ruff, GitHub Actions
- **Backend and infra:** FastAPI, SQLite, PostgreSQL, Docker, Linux
- **AI:** Claude API, OpenAI API, tool-use agents, structured outputs, LLM-as-judge
- **Coding agents I evaluate and work with:** Claude Code, Cursor, Codex, Copilot

### Get in touch

Open to contract work on AI evaluation, agent benchmarks and AI security testing.

- **Email:** [anas.1610017@gmail.com](mailto:anas.1610017@gmail.com)
- **LinkedIn:** [linkedin.com/in/anas-ansari-7870a2158](https://www.linkedin.com/in/anas-ansari-7870a2158/)

For questions about a specific project, an issue or discussion on that repo works too.
