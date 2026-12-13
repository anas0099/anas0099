<h1 align="center">Anas Ansari</h1>

<p align="center">
  Senior Software Engineer &nbsp;·&nbsp; backend architecture &nbsp;·&nbsp; distributed systems at scale &nbsp;·&nbsp; AI evaluation
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/anas0099/anas0099/main/assets/typing-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/anas0099/anas0099/main/assets/typing-light.svg" />
    <img src="https://raw.githubusercontent.com/anas0099/anas0099/main/assets/typing-light.svg" width="554" alt="I write the tasks frontier models fail." />
  </picture>
</p>

<p align="center">
  I design and scale backend platforms that carry real load: event-driven ingestion at <b>17M+ records/day</b>,<br/>
  a Kafka backbone at <b>120M+ events/day</b>, and microservices serving <b>1M+ API requests/day at 99.99% uptime</b>.<br/>
  I own systems end to end, from architecture and data modelling through performance work, observability and production rollout.<br/><br/>
  Alongside that, I build evaluations for frontier AI: tasks that strong coding agents actually fail,<br/>
  and hidden graders that decide, fairly, whether an agent solved the problem or only looked like it did.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Backend_engineering-6%2B_years-24292F?style=for-the-badge" height="26" alt="6+ years backend engineering" />&nbsp;
  <img src="https://img.shields.io/badge/Kafka_events-120M%2B%2Fday-1F6FEB?style=for-the-badge" height="26" alt="120M+ Kafka events per day" />&nbsp;
  <img src="https://img.shields.io/badge/Ingestion-17M%2B_records%2Fday-0B6477?style=for-the-badge" height="26" alt="17M+ records per day ingestion" />&nbsp;
  <img src="https://img.shields.io/badge/Throughput-50%C3%97_(20K%E2%86%921M%2B%2Fday)-8A3324?style=for-the-badge" height="26" alt="50x ingestion throughput, 20K to 1M+ records per day" />&nbsp;
  <img src="https://img.shields.io/badge/API-1M%2B_req%2Fday_%C2%B7_99.99%25_uptime-2EA043?style=for-the-badge" height="26" alt="1M+ API requests per day at 99.99% uptime" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AI_evaluation_projects-100%2B-6E40C9?style=for-the-badge" height="26" alt="100+ AI evaluation projects" />&nbsp;
  <img src="https://img.shields.io/badge/Tasks_authored-10000%2B-0B6477?style=for-the-badge" height="26" alt="10000+ tasks authored" />&nbsp;
  <img src="https://img.shields.io/badge/Reviewed_%26_audited-10000%2B-8A3324?style=for-the-badge" height="26" alt="10000+ tasks reviewed and audited" />&nbsp;
  <img src="https://img.shields.io/badge/Model_families_evaluated-20%2B-14746F?style=for-the-badge" height="26" alt="20+ model families evaluated" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/anas-ansari-7870a2158/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" height="26" alt="LinkedIn" /></a>&nbsp;
  <a href="mailto:anas.1610017@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" height="26" alt="Email" /></a>&nbsp;
  <a href="https://github.com/search?q=is%3Apr+author%3Aanas0099+is%3Apublic+-user%3Aanas0099&type=pullrequests"><img src="https://img.shields.io/badge/Open_source-PRs-24292F?style=for-the-badge&logo=git&logoColor=white" height="26" alt="Open-source pull requests" /></a>&nbsp;
  <img src="https://img.shields.io/badge/Open_to-Backend_%C2%B7_AI_engineering_%C2%B7_AI_evaluation-2EA043?style=for-the-badge" height="26" alt="Open to backend, AI engineering and AI evaluation roles" />
</p>

> [!IMPORTANT]
> ### 🔒 Most of my work is private
> **6+ years of production backend code, 10K+ pull requests and 100+ AI evaluation projects** live in private company and client repositories under NDA, so the activity graph on this profile shows only a small slice of what I ship. The projects further down are original, open-source work in the same areas.

---

## 💼 Experience

### Senior Software Engineer II · [Cyware Labs](https://cyware.com)
<sub>September 2020 – Present · Software Engineer → Software Engineer II → Senior Software Engineer → Senior Software Engineer II</sub>

Backend and distributed systems for an enterprise cybersecurity platform.

- **Led the company's largest enterprise migration** end to end, from architecture through production rollout.
- **Architected high-throughput ingestion** with Python, AWS Lambda, S3, Kafka and PostgreSQL, scaling to **17M+ records/day**. Redesigned the processing flow and removed redundant PostgreSQL writes, lifting throughput from **20K to 1M+ records/day**.
- **Built a Kafka messaging architecture** handling **120M+ events/day**, cutting system failure rates by 30%.
- **Split a monolith into microservices**, improving scalability by 40% and response time by 25%. Services on AWS Lambda, Docker and Kubernetes serve **1M+ API requests/day at 99.99% uptime**.
- **Performance and reliability:** PostgreSQL query latency down 50% through indexing and schema work, storage down 40% with Redis caching, incident resolution time down 35% with Sentry, Prometheus and Grafana.
- **Event-driven, RAG-ready data pipelines** for contextual retrieval and AI analytics.
- **Mentored engineers** on backend architecture, cloud-native development, CI/CD and code quality.

#### 🏛️ Systems I designed and scaled

| System | Scale | Architecture and impact |
| --- | --- | --- |
| **Event-driven ingestion platform** | 17M+ records/day | Python on AWS Lambda, S3 staging, Kafka and PostgreSQL. Reworked the processing flow and cut redundant writes for a **50× throughput gain** (20K → 1M+ records/day) without adding hardware. |
| **Kafka messaging backbone** | 120M+ events/day | Decoupled producers from consumers so slow downstream services stop stalling ingestion. System failure rate down 30%. |
| **Microservices platform** | 1M+ API requests/day · 99.99% uptime | Monolith split into services on AWS Lambda, Docker and Kubernetes. Scalability up 40%, response time down 25%, server load down 35%. |
| **Data and storage layer** | Large-scale history | Indexing and schema redesign for 50% lower PostgreSQL latency, Redis caching for 40% less storage, and an S3 timeline architecture for long-term historical tracking. |
| **Observability** | Production-wide | Sentry, Prometheus and Grafana across services. Incident resolution time down 35%. |
| **Enterprise migration** | Largest deal in company history | Owned architecture, delivery plan and production rollout end to end. |

#### How I design for scale

- **Make the hot path cheap first.** Remove redundant writes, round trips and work on the critical path before reaching for more machines.
- **Decouple with events.** Put a durable log between producers and consumers so load spikes and slow services degrade gracefully instead of cascading.
- **Design the data model for the queries.** Indexes, schema and caching follow real access patterns, measured rather than guessed.
- **Measure before and after.** Metrics, traces and error tracking are part of the design, so every optimisation has a number attached.
- **Migrate without drama.** Staged rollouts, parity checks and a way back, especially when a large customer depends on the system.

### Team Lead (Pod Lead) and Technical Super Reviewer · [Mercor](https://mercor.com)
<sub>2025 – Present · Contract · Remote · Writer → Reviewer → Technical Super Reviewer → Team Lead</sub>

AI training and evaluation for frontier coding agents.

- **Team lead for a pod of task writers and reviewers:** assign work, set the quality bar, unblock technical problems, and track every task from proposal to approval against fixed delivery deadlines.
- **Mentor and onboard** new contributors on task design, verifier engineering, difficulty calibration and the review rubric, with hands-on reviews of their first tasks until they deliver on their own.
- **Final technical reviewer for the team:** check proposals for originality and real-world value, then review finished packages for correctness, cheat-resistance and difficulty before submission.
- **Turn new guidance into team process:** scoring rules, token minimums and difficulty gates become playbooks, checklists and templates the whole pod follows.
- **Build long-horizon agentic tasks** where frontier coding agents work on their own for 4–16 hours and 500K+ tokens: performance engineering on real C codebases, data reconstruction from noisy records, and LLM post-training on a GPU budget.
- **Ship complete packages:** Docker environment, instructions, reference solution, public dev set, hidden test set and an automated scorer with sandbox lockdown and strict compute and time budgets.
- **Calibrate difficulty against frontier agents:** record do-nothing, "obvious approach" and reference scores, run frontier models, and tune until top agents stay below the target while a perfect score stays provably reachable.
- **Harden verifiers** with attack and mutation probes: **27/27 attacks blocked, 18/18 broken solutions caught**, plus native differential testing that found real bugs before release.

**Selected work**

- **Regex engine performance task (16-hour agentic benchmark):** agents speed up a real open-source regex library on an emulated embedded target, with a frozen exact grader and hidden held-out workloads on a log-scale score. Reference 0.17 vs 0.06 for the obvious approach. Differential testing and mutation probes found **3 real bugs** in the reference fast path before release.
- **LLM post-training tasks (GPU fine-tuning):** agents fine-tune Qwen2.5-0.5B in 4 hours on an H100 to learn long multiplication and program execution, graded on accuracy with a strict limit on drift from the base model. I built the reference with LoRA (rank 64) and KL replay, traced the failures to the recipe rather than the task, and lifted the reference score from **0.02 to 0.86**.
- **Replica read router (distributed systems):** agents write a read router for a replicated database simulator, scored on routing quality behind hard safety gates. Reference 0.27 vs baseline 0, one plainly named test per instruction rule, **34/34 automated quality checks passed**.

<details>
<summary><b>📂 All projects I worked on (click to expand)</b></summary>

<br/>

| When | Project | Role | What I did |
| --- | --- | --- | --- |
| Mar – Apr 2026 | SWE agent trajectories | Author · reviewer | Solved 25+ real issues in Python, Go and Rust open-source repos with verified patches and step-by-step agent trajectories |
| Mar – Jun 2026 | Code reasoning QA | Author · reviewer | Rubric-graded questions on root cause, architecture, PR triage and debugging, calibrated with LLM grading |
| Mar – Jun 2026 | Coding-assistant baselines | Solver | Head-to-head runs of AI coding assistants on broken-system debugging tasks, with trajectories and latency data |
| Mar – Jul 2026 | Skill uplift tasks | Author | Expert skill documents with paired tasks that measure whether agents improve with the skill |
| Mar 2026 | Terminal agent task | Author | A terminal-bench style task with environment, tests and reference solution |
| Apr – May 2026 | Document-generation trajectories | Author | Fixed document-generation scripts inside model trajectories for professional writing tasks |
| May 2026 | Tool-use reasoning annotation | Annotator | Rewrote agent reasoning in customer-service tool-use trajectories across retail, tech support and telecom |
| May – Jun 2026 | Technical QA benchmark | Author · reviewer | A hard system-design QA task, then review of 100+ benchmark PRs against a 40-point QC rubric |
| May – Sep 2026 | Preference ranking | Annotator · auditor | Pairwise and pointwise judging of coding-agent trajectories, with audits of other annotators |
| Jun – Aug 2026 | Patch verification | Reviewer · super reviewer | 100+ AI-generated patches checked against the prompt with custom unit tests run in Docker |
| Jul – Aug 2026 | RL environments for app building | Reviewer | ~60 browser app-building environments: ran the apps, checked oracles, rubrics and model trials |
| Jul – Oct 2026 | Codebase comprehension QA | Author → super reviewer | Architecture, root-cause, onboarding and API questions on large open-source repos, 200+ tasks written or reviewed |
| Aug 2026 | GPU kernels | Author | Reference CUDA kernels for low-precision ops (fp8, NVFP4) used in kernel-generation evals |
| Aug – Oct 2026 | Agentic coding tasks from real issues | Reviewer · super reviewer | ~100 issue-derived tasks with rubrics that grade both outcome and engineering process |
| Aug – Oct 2026 | Full-stack app-building benchmark | Author · super reviewer | 60+ app tasks with browser-driven rubric graders, 70+ PRs, hardened into a target difficulty band |
| Sep – Nov 2026 | Long-running SWE tasks | Auditor | Build-from-spec tasks audited for leakage, reward hacking and flaky tests across multi-run results |
| Sep – Oct 2026 | SWE task QC | Reviewer | Paired QC annotation with inter-annotator agreement on SWE tasks and model rollouts |
| Sep, Nov 2026 | Context compaction | Author · reviewer | Golden summaries of long agent sessions and the rubrics that grade them |
| Oct 2026 | Trajectory side-by-side | Reviewer | Rated blinded coding-agent runs per task with written critiques |
| Oct 2026 | Long-horizon systems benchmarks | Author | Query joins, storage compaction, lock manager, crash-safe key-value store, replica read router, LLM post-training, with CI frontier-agent trials |
| Oct – Dec 2026 | Expert engineering documents | Author | ~20 mechanical, industrial and IT-governance tasks with Excel, Word, slide, DXF and STEP/STL deliverables |
| Oct – Nov 2026 | Vision grounding | Author · reviewer | Adversarial object-counting tasks with segmentation masks |
| Nov 2026 | Long-horizon engineering tasks | Team lead · author | 4–16 hour tasks: C performance, data reconstruction, legacy program ports, chip design, CAD/CAM |
| Nov 2026 | Long-horizon task review | Reviewer · super reviewer · auditor | Peer review, super review and audit of other authors' long-horizon packages |
| Nov 2026 | Multi-turn iOS agents | Author | SwiftUI / Swift 6 starter apps with five-turn feature scripts and reference builds |
| Nov 2026 | Subagent delegation | Author | Delegation plans and rubrics for multi-agent coding runs |
| Nov – Dec 2026 | Application security benchmark | Pod lead · author | 7 tasks with auth flaws planted in real web backends, graded on detect, exploit and fix |
| Dec 2026 | Memory-safety challenges | Author | 3 C exploitation challenges with fail-closed differential verifiers |
| Dec 2026 | Task integrity audits | Auditor | ~170 audits for reward hacks, answer leaks, unstated rules and broken tasks |

</details>

### AI Training Reviewer, Agentic Coding and MCP · [micro1](https://micro1.ai)
<sub>June 2026 – Present · Contract · Remote · MCP agentic coding project</sub>

Review and build training and benchmark data that teaches frontier LLMs to solve real software problems with tools through MCP (Model Context Protocol).

- **Review MCP agentic coding tasks** against a 7-point quality bar: provenance, MCP necessity, instruction alignment, verifier integrity, environment, calibration and code quality.
- **Run every task end to end in Docker:** the reference scores full marks, empty solutions score zero, and the verifier can't be gamed from inside the agent's sandbox.
- **Write evidence-backed verdicts** that point to exact files and failing cases, and guide authors through fixes for leaked answers, untested rules, ambiguous instructions and weak test data.
- **Check model rollouts** against the difficulty target (only 1–2 of 6 frontier-model runs pass) and confirm failures come from real reasoning gaps, not broken tasks.
- **Author MCP coding tasks** where the model must discover and call tools to solve real engineering problems, each with a repo snapshot, an MCP tool layer, a reference solution and an automated verifier.
- **Engineer tamper-resistant graders:** differential test grids judged outside the sandbox, mutation testing that proves wrong solutions fail, and generated hidden answers the model can't read or forge.
- **Ran a build-and-review pipeline across 10 MCP tasks**, fixing recurring blockers: verifiers never run end to end, answers reachable from the agent's process, and test data that never exercised a rule (paging, ordering, exact boundaries).

### 🎓 Education

- **M.S. in Computer Science**, Wolf University, Europe · 2025 · GPA 10/10
- **B.Tech in Computer Science and Engineering**, KIET Group of Institutions, Ghaziabad · 2020 · CGPA 9.05/10

---

## 🧪 Evaluation work

Since 2025 I've worked on evaluation for frontier models and coding agents, on **100+ projects** as an author, reviewer, super reviewer, auditor and pod lead. The job is adversarial on both sides: build a task a strong model can't fake its way through, then attack my own grader until a wrong answer can't pass either.

| Area | Role | What I built or checked |
| --- | --- | --- |
| **Long-horizon engineering** | Author · reviewer · auditor | Multi-hour agent tasks: speeding up real C libraries under exact-output checks, porting legacy engineering programs from a manual and archived runs, recovering hidden state from noisy sensor data, chip-design, CAD/CAM and data-engineering problems. Sandboxed, no-network graders. |
| **Systems performance** | Author | Query execution, storage compaction, distributed coordination, crash safety, overload control and small-model post-training, each with a workload generator, an independent checker and baseline and ceiling score anchors. |
| **Application security** | Author · pod lead | Authentication and authorization flaws planted in real open-source web backends, with look-alike safe code as decoys, graded in three stages: detect, exploit, fix. |
| **Memory safety** | Author | C exploitation challenges (heap overflow, use-after-free, out-of-bounds index) under PIE, ASLR, NX and full RELRO. Differential verifiers: the vulnerable build must fall and the fixed build must hold. |
| **Expert engineering documents** | Author | Mechanical, industrial and IT-governance analysis from messy PDFs, spreadsheets and Word files with planted cross-document traps. Deliverables in Excel, Word, slides, DXF and STEP/STL, graded by weighted rubrics. |
| **Full-stack app building** | Author · super reviewer | 60+ app-generation tasks (Astro/Svelte, Rust Axum, Express, Postgres) with browser-driven rubric graders, hardened into a target difficulty band with CI kept green. |
| **Codebase comprehension** | Author · super reviewer | Architecture, root-cause, onboarding and API questions on large open-source repos, with golden answers, positive and negative rubrics, convincing distractor answers and offline containers. |
| **SWE agent tasks** | Author · reviewer | Agent trajectories and verified patches on real issues in Python, Go and Rust repos. Review of issue-derived tasks whose rubrics grade both the outcome and the engineering process. |
| **MCP agentic coding** | Reviewer · author | Tasks where the model must discover and call tools through MCP servers: repo snapshot, tool layer, reference solution and verifier, reviewed end to end in Docker against a 7-point quality bar. |
| **Mobile agents** | Author | Multi-turn SwiftUI / Swift 6 evals: starter apps, five-turn feature scripts with time-zone, migration and accessibility traps, reference builds and runs across model tiers. |
| **GPU kernels** | Author | Reference CUDA kernels for low-precision ops (fp8, NVFP4) used in kernel-generation evals. |
| **RL environments** | Reviewer | Browser app-building environments: ran the apps, checked oracles, rubrics and model trials. |
| **Task integrity** | Auditor | ~170 audits for reward hacks, answer leaks, unstated rules and broken tasks, every finding tied to a file and line. Verdicts held up under independent adjudication. |
| **Patch verification** | Reviewer | 100+ AI-generated patches checked with custom unit tests run in Docker. |
| **Preference and trajectories** | Annotator · auditor | Pairwise and pointwise judging of coding-agent output, side-by-side trajectory review, audits of other annotators, head-to-head comparisons of coding assistants. |
| **Context, vision and tool use** | Annotator · reviewer | Golden summaries and rubrics for long-context compaction, adversarial object counting with segmentation masks, reasoning rewrites for tool-use agents, skill-document uplift tests. |

### ✅ What a task needs before I ship it

- **Both ends measured.** The reference solution scores full marks and a do-nothing run scores zero. If the empty run scores anything, the grader is reading the wrong thing.
- **Answers out of reach.** Hidden tests and expected outputs live in a separate verifier image with no network, copied in only after the agent stops.
- **Fail closed.** If setup, install or parsing breaks, the score is 0. A stale or planted reward file never counts.
- **Near-misses fail.** Plausible wrong answers and look-alike safe code are part of the test set, because that is where weak graders give away points.
- **Every graded rule is stated.** If the grader checks a path, a key, a format or a time limit, the instructions say so, without giving away the method.
- **Difficulty is measured, not guessed.** Repeated runs across several model families, aiming for a band where the best models still fail often enough to learn something.
- **Clean package.** A scan for leaked names, local paths and answers, a duplicate check against earlier tasks, and a hash receipt so the reviewed files are the shipped files.

### 🔍 What I look for when I review someone else's task

Answer leakage · instruction realism · clarity · verifier integrity · grading alignment. When an agent fails, the first question is *why*: did it reason badly, is the verifier wrong, or did the infrastructure break? Each finding comes with the file, the line and what it does to the score.

---

## 🌍 Open source

My PRs to [**Harbor**](https://github.com/harbor-framework/harbor), an open framework for evaluating agents, come from the same habit as the review work: read the grader, find the case where it scores the wrong thing, fix it narrowly, and add the test that fails without the fix.

- **Verifiers that passed by accident.** The generated SWE-bench and FeatBench `test.sh` only wrote a reward at the very end, so a failure during install or test-patch apply could leave a stale or planted reward in place. Now the reward starts at 0 and only a full resolution sets it to 1. 7 of 10 new test cases fail on the old template.
- **A task file that couldn't be rewritten.** Mixed string and object entries in `artifacts` parse fine, but writing the config back crashed with a `TypeError`, which broke `harbor task update` on real Terminal-Bench tasks.
- **Silently dropped settings.** A numeric `memory = 4096` in the legacy field was thrown away, so the task ran with default memory and nobody was told. It now fails validation with a pointer to `memory_mb`.
- **A lint rule with blind spots.** `verifier-network-download` missed `curl -LO`, `curl -fsSLo FILE` and `--remote-name`. Clustered short options are now split before the check. Over all 155 Terminal-Bench tasks the findings stayed at 425, so no new false positives.

<!-- activity:start -->

**5 pull requests** to repositories I don't own · 0 merged · 5 open

**[harbor-framework/adapters](https://github.com/harbor-framework/adapters)**

- [#180 fix(featbench): fail closed when the generated verifier exits early](https://github.com/harbor-framework/adapters/pull/180) `OPEN`
- [#178 fix(swebench): fail closed when the generated verifier exits early](https://github.com/harbor-framework/adapters/pull/178) `OPEN`

**[harbor-framework/harbor](https://github.com/harbor-framework/harbor)**

- [#4808 fix(lint): catch clustered curl options and --remote-name in verifier-network-download](https://github.com/harbor-framework/harbor/pull/4808) `OPEN`
- [#4804 fix(task): reject non-string legacy memory/storage instead of dropping them](https://github.com/harbor-framework/harbor/pull/4804) `OPEN`
- [#4803 fix(task): write mixed string/object artifacts lists in model_dump_toml](https://github.com/harbor-framework/harbor/pull/4803) `OPEN`

<sub>Updated daily from the GitHub API by a workflow in this repo.</sub>

<!-- activity:end -->

---

## 🚀 Projects

**[coding-agent-eval](https://github.com/anas0099/coding-agent-eval)**: runs coding agents on repo-level tasks in a fresh Docker sandbox per trial (`--network none`, resource limits), grades with tests the agent never saw, and reports unbiased pass@k, k-of-n, refusals, turns, tokens and cost. Infrastructure errors are kept out of the model's score.

**[agent-task-lint](https://github.com/anas0099/agent-task-lint)**: a linter and verifier for agent benchmark tasks. 41 rules across structure, leakage, reward hacking, unstated requirements, Dockerfile hygiene and runtime checks. Reads graders with `ast` to see the paths, keys and formats they really check. SARIF output for GitHub code scanning.

**[vulnbench-auth](https://github.com/anas0099/vulnbench-auth)**: can an agent find and *correctly* fix broken access control? A multi-tenant FastAPI app with 8 planted vulnerability variants and a 55-test hidden regression suite, so deleting the endpoint doesn't count as a fix.

**[prompt-injection-lab](https://github.com/anas0099/prompt-injection-lab)**: indirect prompt injection against tool-using coding agents. 12 scenarios across 10 injection placements, 9 composable defenses, and a measure of how much attack success each defense removes against how much useful work it costs.

**[agent-trace-analytics](https://github.com/anas0099/agent-trace-analytics)**: turns Claude Code, Copilot Chat and OpenAI-style session logs into latency, tool-use, failure, loop, token and cost metrics, with an offline HTML report and a `--redact` mode so only numbers leave your machine.

<details>
<summary><strong>Earlier and smaller repositories</strong></summary>

<br/>

[capstone-backend](https://github.com/anas0099/capstone-backend): a Spring Boot e-commerce API with JWT auth, role-based access, cart and orders (Java 17, Spring Security, JPA).
[Linear-Regression](https://github.com/anas0099/Linear-Regression): a machine-learning course exercise in Octave, kept for history.

</details>

### 🧰 Tools I built for my own workflow

Private for now. Several are on the way as open-source rewrites with synthetic data.

- Pre-upload checks: a scanner for leaked names, secrets and local paths, a duplicate-task finder, and hash receipts that prove a package didn't change after review
- A range fetcher that pulls single files out of huge CI artifact zips without downloading them
- A multi-run harness that calibrates task difficulty against open-weights models through tool calling
- Office-file automation: real footnotes in Word, text boxes in Excel, and formula recalculation without Excel installed
- Segmentation-mask helpers for vision tasks (box and point prompts, RLE)
- A status dashboard that tracks a large task pipeline from a list dump
- A recovery tool that rebuilt hundreds of lost coding-agent chats into a searchable Markdown index

---

## 🛠️ Stack

| | |
| --- | --- |
| **Languages** | Python · Go · Java · TypeScript/JavaScript · C/C++ · CUDA · Swift · SQL · Bash |
| **Backend and data** | FastAPI · microservices · event-driven architecture · Kafka · PostgreSQL · Redis · Elasticsearch · REST APIs · data pipelines · system design |
| **Cloud and DevOps** | AWS Lambda · Amazon S3 · Docker · Kubernetes · CI/CD · Prometheus · Grafana · Sentry |
| **AI and LLM** | Agentic benchmarks · MCP · verifier and reward design · LoRA fine-tuning · RAG · model evaluation and rubrics |
| **Evaluation** | Task and verifier design · hidden tests · LLM-as-judge rubrics · difficulty calibration · pass@k · failure analysis |
| **Testing** | pytest · Jest · Playwright · GitHub Actions |
| **Sandboxes** | Docker · gVisor · QEMU · Linux · Keycloak |
| **Files and CAD** | openpyxl · python-docx · reportlab · ezdxf · build123d · trimesh |
| **Agents I evaluate and work with** | Claude Code · Codex · Cursor · Copilot |

---

## 📫 Get in touch

Open to Backend, AI Engineering, LLM Infrastructure, Applied AI and AI Evaluation roles, and open to relocation.

**Email:** [anas.1610017@gmail.com](mailto:anas.1610017@gmail.com) · **LinkedIn:** [linkedin.com/in/anas-ansari-7870a2158](https://www.linkedin.com/in/anas-ansari-7870a2158/)

For questions about a specific project, an issue or discussion on that repo works too.
