<h1 align="center">Hi, I'm Anas 👋</h1>

<p align="center">
  <b>I build evaluations, benchmarks and security tests for AI coding agents and frontier models.</b>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/anas-ansari-7870a2158/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:anas.1610017@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <img src="https://img.shields.io/badge/Open_to_work-AI_evaluation-2EA043?style=for-the-badge" alt="Open to work">
</p>

I design tasks that frontier models actually fail, write the hidden tests and rubrics that grade them fairly, and harden them so they can't be gamed. I also review and audit other experts' tasks and judge model output side by side, across software engineering, systems performance, security, hardware, mechanical engineering and vision.

> [!NOTE]
> Most of my work lives in **private repositories under NDA**, so the public activity on this profile is only a small slice of it. The projects below are original, open-source work that shows the same kind of thing.

## 🧪 What I do

<table>
<tr>
<td width="34%" valign="top">

### 🏗️ Build

- Long-horizon benchmark tasks for coding agents
- Hidden graders, reference solutions and rubrics, sandboxed so agents can't cheat
- Difficulty calibration with repeated runs across frontier and open-weights models
- Security benchmarks: planted vulnerabilities in web backends and low-level C, graded on detect, exploit and fix
- Full-stack app, codebase QA, multi-turn iOS and document-heavy expert tasks
- Reference GPU kernels for kernel-generation evals
- Agent trajectories and verified patches on real open-source issues

</td>
<td width="33%" valign="top">

### 🔍 Review & audit

- Reviewed, super-reviewed and audited hundreds of benchmark tasks by other experts
- Hunted reward hacks, answer leaks, unstated requirements, flaky tests and broken graders
- Verified AI-generated patches with custom unit tests
- Led a small team of task authors and set packaging and QC standards

</td>
<td width="33%" valign="top">

### ⚖️ Judge & annotate

- Pairwise and pointwise preference judging of coding-agent output
- Side-by-side trajectory review and annotator audits
- Head-to-head comparisons of AI coding assistants
- Long-context summary evaluation
- Vision grounding and object counting
- Reasoning annotation for tool-use agents

</td>
</tr>
</table>

## 🚀 Featured projects

| Project | What it does |
| --- | --- |
| [**coding-agent-eval**](https://github.com/anas0099/coding-agent-eval) | Runs coding agents on repo-level tasks in local or Docker sandboxes, grades with hidden tests, reports pass@k, k-of-n, turns and cost |
| [**agent-task-lint**](https://github.com/anas0099/agent-task-lint) | Linter and verifier for agent benchmark tasks: leakage, reward hacking, unstated requirements, oracle and null-agent checks, SARIF output |
| [**vulnbench-auth**](https://github.com/anas0099/vulnbench-auth) | Measures whether AI agents can find and correctly fix broken access control in a multi-tenant API, with exploit tests plus regression tests |
| [**prompt-injection-lab**](https://github.com/anas0099/prompt-injection-lab) | Test bench for indirect prompt injection against coding agents: attack success vs utility, and how much each defense really helps |
| [**agent-trace-analytics**](https://github.com/anas0099/agent-trace-analytics) | Turns coding-agent session logs into numbers: latency, tool usage, failures, loops, tokens and cost |
| [**capstone-backend**](https://github.com/anas0099/capstone-backend) | Java Spring Boot e-commerce API with JWT auth, role-based access, cart and orders |

## 🌍 Open-source contributions

PRs to [Harbor](https://github.com/harbor-framework/harbor), an open framework for evaluating agents:

- [adapters#178](https://github.com/harbor-framework/adapters/pull/178) · [adapters#180](https://github.com/harbor-framework/adapters/pull/180): SWE-bench and FeatBench adapters fail closed when the generated verifier exits early
- [harbor#4803](https://github.com/harbor-framework/harbor/pull/4803): write mixed string/object artifact lists correctly in TOML
- [harbor#4804](https://github.com/harbor-framework/harbor/pull/4804): reject bad legacy memory/storage values instead of silently dropping them
- [harbor#4808](https://github.com/harbor-framework/harbor/pull/4808): lint catches clustered curl options and `--remote-name` downloads in verifiers

## 🛠️ Skills

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-F05138?style=flat-square&logo=swift&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)

**Evaluation and testing**

![Benchmark design](https://img.shields.io/badge/Benchmark_design-6E40C9?style=flat-square)
![LLM as judge](https://img.shields.io/badge/LLM--as--judge-6E40C9?style=flat-square)
![Rubrics](https://img.shields.io/badge/Rubric_design-6E40C9?style=flat-square)
![Difficulty calibration](https://img.shields.io/badge/Difficulty_calibration-6E40C9?style=flat-square)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Jest](https://img.shields.io/badge/Jest-C21325?style=flat-square&logo=jest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

**Infra and data**

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-FF4438?style=flat-square&logo=redis&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)

**AI and coding agents**

![Claude API](https://img.shields.io/badge/Claude_API-D97757?style=flat-square&logo=anthropic&logoColor=white)
![OpenAI API](https://img.shields.io/badge/OpenAI_API-412991?style=flat-square)
![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-412991?style=flat-square)
![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square)
![Copilot](https://img.shields.io/badge/Copilot-24292F?style=flat-square&logo=githubcopilot&logoColor=white)

## 📫 Get in touch

Open to work on AI evaluation, agent benchmarks and AI security testing.

- **Email:** [anas.1610017@gmail.com](mailto:anas.1610017@gmail.com)
- **LinkedIn:** [linkedin.com/in/anas-ansari-7870a2158](https://www.linkedin.com/in/anas-ansari-7870a2158/)

For questions about a specific project, an issue or discussion on that repo works too.
