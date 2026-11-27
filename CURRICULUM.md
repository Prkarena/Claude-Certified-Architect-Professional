# Curriculum and Progress

This is the master plan. We learn **one domain at a time**, and the domains are ordered so that
each one builds on the ones before it. Each lesson covers one official objective (sub-domain) and
takes about **1 hour**.

Built from the official CCAR-P (Claude Certified Architect – Professional) Exam Guide v1.0 (effective July 2026), Section 6.

## Exam facts
| | |
|---|---|
| Questions | 63 (multiple-choice and multiple-response) |
| Time | 120 minutes (about 2 minutes per question) |
| Pass mark | 720 on a 100 to 1,000 scale |
| Fee | $175 USD (United States Dollar), Pearson VUE |

## Why this order (not the exam's 1-to-7 numbering)
The exam numbers domains 1 to 7, but Domain 1 (Solution Design) assumes you already know models,
prompts, tools, and RAG (Retrieval-Augmented Generation). So we learn the building blocks first, then design with them, then measure,
secure, and operate what we designed.

```mermaid
flowchart LR
    P1["Phase 1<br/>D2 Models & Prompting<br/>(the base)"] --> P2["Phase 2<br/>D3 Integration<br/>(tools, MCP, RAG)"]
    P2 --> P3["Phase 3<br/>D1 Solution Design<br/>(combine the blocks)"]
    P3 --> P4["Phase 4<br/>D4 Evaluation<br/>(measure it)"]
    P4 --> P5["Phase 5<br/>D5 Governance<br/>(make it safe)"]
    P5 --> P6["Phase 6<br/>D6 Stakeholders & Lifecycle<br/>(deliver it)"]
    P6 --> P7["Phase 7<br/>D7 Dev Productivity<br/>(operate it)"]
    P7 --> P8["Phase 8<br/>Capstone + Mocks"]
```

| Phase | Domain | Exam weight | ~Questions | Why it comes here |
|---|---|---|---|---|
| 1 | D2 Claude Models, Prompting & Context Engineering | 13% | 8 | Vocabulary for everything: models, tokens, prompts, context |
| 2 | D3 Integration | 19% | 12 | The building blocks: tools, MCP (Model Context Protocol), auth, RAG, observability |
| 3 | D1 Solution Design & Architecture | 17% | 11 | Needs D2 and D3 to combine blocks into patterns and agents |
| 4 | D4 Evaluation, Testing & Optimization | 16% | 10 | You can only measure a system once you know how it's built |
| 5 | D5 Governance, Safety & Risk | 14% | 9 | Guardrails and HITL (Human-In-The-Loop) sit on top of prompts, tools, and evals |
| 6 | D6 Stakeholder Communication & Lifecycle | 14% | 9 | Explaining trade-offs needs all the technical knowledge above |
| 7 | D7 Developer Productivity & Operational Enablement | 7% | 4 | Claude Code for teams reuses MCP, permissions, and debugging |
| 8 | Capstone and mock exams | all | 63 | Practice the whole exam |

## Writing rule: abbreviations
Every short form is written with its full form in brackets on first use in each lesson, for example
"SLA (Service Level Agreement)". Each lesson ends with an **Abbreviations** table, and
[GLOSSARY.md](GLOSSARY.md) lists every term in the course. Maintained with `tools/abbreviations.py`.

## How to think on this exam: 6 rules
1. **Fix the failing component**, not something nearby.
2. **Remove capabilities a role does not need**; don't just log or guard them.
3. **Structural fixes beat blunt ones** (caching beats truncating; routing beats blindly shrinking the model).
4. **Proportionate**: the simplest design that meets the business need and SLA.
5. **Governance and evaluation are built in from day one**, not added later.
6. **Evidence over intuition**: metrics, eval datasets, logs.

## Trap names (used in every answer explanation)
| Trap | What it looks like |
|---|---|
| Guard-instead-of-remove | Logging or confirming a dangerous capability instead of removing it |
| Blunt instrument | Truncating context, picking the smallest/largest model regardless of fit |
| Wrong layer | Blaming the model when retrieval, data, or the prompt is at fault |
| Detective-for-preventive | Auditing after the fact when you could prevent the problem |
| Over-engineering | Multi-agent or fine-tuning when a simple workflow would do |
| Capability bloat | Giving an agent many tools or a huge context it doesn't need |
| Vibes-based evaluation | "It looks good" instead of a measured eval |
| Compliance afterthought | Handling PII (Personally Identifiable Information), GDPR (General Data Protection Regulation), HIPAA (Health Insurance Portability and Accountability Act) at the end instead of in the design |

---

## Lesson plan
Status: ✅ written, ⬜ not written yet. Track your own progress in `my-notes.md`. "Obj" quotes the official objective each lesson covers.
Every official objective is covered by at least one lesson. Each phase ends with a review quiz
(about 15 mixed questions for that domain).

Start with [lessons/0-start-here.md](lessons/0-start-here.md).

### Phase 1: Domain 2, Claude Models, Prompting & Context Engineering (13%)
Folder and overview: [lessons/1-domain2-models-prompting/](lessons/1-domain2-models-prompting/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 1.1 | [What an LLM (Large Language Model) is, Claude models, choosing one](lessons/1-domain2-models-prompting/1.1-claude-models-and-selection.md) | Select appropriate Claude models based on trade-offs | ✅ |
| 1.2 | [The Messages API (Application Programming Interface): roles, system prompt, tokens, parameters](lessons/1-domain2-models-prompting/1.2-messages-api.md) | Foundation for all D2 objectives | ✅ |
| 1.3 | [Prompting techniques: zero-shot, few-shot, chain-of-thought](lessons/1-domain2-models-prompting/1.3-prompting-techniques.md) | Apply prompt engineering techniques | ✅ |
| 1.4 | [System prompts, templates and guardrails](lessons/1-domain2-models-prompting/1.4-system-prompts-guardrails.md) | Design system prompts, templates, and guardrails | ✅ |
| 1.5 | [Context windows and token management](lessons/1-domain2-models-prompting/1.5-context-and-tokens.md) | Optimize context windows and manage token usage | ✅ |
| 1.6 | [Prompt reuse: caching, modular prompts, Skills](lessons/1-domain2-models-prompting/1.6-prompt-reuse-caching-skills.md) | Implement prompt reuse strategies | ✅ |
| 1.R | [Domain 2 review quiz](lessons/1-domain2-models-prompting/1.R-review-quiz.md) | all D2 | ✅ |

### Phase 2: Domain 3, Integration (19%)
Folder and overview: [lessons/2-domain3-integration/](lessons/2-domain3-integration/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 2.1 | Tool use fundamentals: how Claude calls functions | Foundation for all D3 objectives | ⬜ |
| 2.2 | MCP vs. API/CLI vs. agent-to-agent | Evaluate connection protocols and select the integration mechanism | ⬜ |
| 2.3 | Capability bloat in tool and agent configuration | Evaluate tool/agent configuration for capability bloat | ⬜ |
| 2.4 | Authentication and authorization gaps | Analyze authn/authz requirements to identify security gaps | ⬜ |
| 2.5 | RAG part 1: embeddings, chunking, indexing | Design a RAG pipeline with chunking and indexing strategies | ⬜ |
| 2.6 | RAG part 2: retrieval matched to data shape and query | Apply retrieval strategies matched to data shape and query pattern | ⬜ |
| 2.7 | Progressive discovery vs. monolithic context | Evaluate progressive discovery vs. monolithic context strategy | ⬜ |
| 2.8 | Accuracy vs. latency configuration decisions | Evaluate accuracy-latency trade-offs and justify configuration | ⬜ |
| 2.9 | Observability challenges at scale | Analyze observability challenges and select monitoring strategies | ⬜ |
| 2.R | Domain 3 review quiz | all D3 | ⬜ |

### Phase 3: Domain 1, Solution Design & Architecture (17%)
Folder and overview: [lessons/3-domain1-solution-design/](lessons/3-domain1-solution-design/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 3.1 | From business problem to AI (Artificial Intelligence) solution; business value pillars | Translate business problems; align to value pillars (efficiency, transformation, productivity, cost, SLAs) | ⬜ |
| 3.2 | End-to-end architecture: input, processing, output, feedback | Design end-to-end architectures with feedback loops | ⬜ |
| 3.3 | Patterns: augmented LLM, workflows, agents | Select architectural patterns (workflow, agentic, augmented LLM) | ⬜ |
| 3.4 | Multi-agent systems and orchestration | Design multi-agent systems and orchestration strategies | ⬜ |
| 3.5 | Decomposing complex problems | Apply decomposition techniques | ⬜ |
| 3.R | Domain 1 review quiz | all D1 | ⬜ |

### Phase 4: Domain 4, Evaluation, Testing & Optimization (16%)
Folder and overview: [lessons/4-domain4-evaluation/](lessons/4-domain4-evaluation/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 4.1 | Evaluation metrics: accuracy, latency, cost, safety, security | Define evaluation metrics | ⬜ |
| 4.2 | Eval datasets and mixed test methods (code, LLM-judge, human) | Design evaluation datasets and test frameworks | ⬜ |
| 4.3 | A/B (two-version comparison) testing and iterative improvement | Conduct A/B testing and iterative improvements | ⬜ |
| 4.4 | Diagnosing failures: prompt, hallucination, retrieval, model mismatch | Diagnose system issues | ⬜ |
| 4.5 | Optimizing tokens, latency and cost | Optimize token usage, latency, and cost-performance | ⬜ |
| 4.6 | Monitoring performance with logs and observability tools | Monitor system performance | ⬜ |
| 4.R | Domain 4 review quiz | all D4 | ⬜ |

### Phase 5: Domain 5, Governance, Safety & Risk Management (14%)
Folder and overview: [lessons/5-domain5-governance/](lessons/5-domain5-governance/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 5.1 | Risks, limitations and failure modes of LLM systems | Identify risks, limitations, and failure modes | ⬜ |
| 5.2 | Guardrails and safety controls (incl. prompt injection) | Implement guardrails and safety controls | ⬜ |
| 5.3 | Human-in-the-loop validation | Apply human-in-the-loop validation strategies | ⬜ |
| 5.4 | Compliance: GDPR, HIPAA, FedRAMP (Federal Risk and Authorization Management Program) for architects | Ensure compliance with regulations | ⬜ |
| 5.5 | Ethical AI: bias, fairness, transparency | Address ethical AI considerations | ⬜ |
| 5.R | Domain 5 review quiz | all D5 | ⬜ |

### Phase 6: Domain 6, Stakeholder Communication & Lifecycle Management (14%)
Folder and overview: [lessons/6-domain6-stakeholders-lifecycle/](lessons/6-domain6-stakeholders-lifecycle/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 6.1 | Structured discovery and requirement gathering | Conduct structured discovery | ⬜ |
| 6.2 | Communicating decisions and trade-offs | Communicate architectural decisions and trade-offs | ⬜ |
| 6.3 | Feedback loops, expectations and SLAs | Manage stakeholder feedback and expectation alignment | ⬜ |
| 6.4 | Architecture documentation and implementation guidance | Document architectures and provide guidance | ⬜ |
| 6.5 | Lifecycle: discovery, design, handoff, monitoring, iteration | Support lifecycle phases | ⬜ |
| 6.R | Domain 6 review quiz | all D6 | ⬜ |

### Phase 7: Domain 7, Developer Productivity & Operational Enablement (7%)
Folder and overview: [lessons/7-domain7-dev-productivity/](lessons/7-domain7-dev-productivity/README.md)
| # | Lesson | Official objective | Status |
|---|---|---|---|
| 7.1 | Configuring Claude Code for teams | Configure Claude tools and environments for teams | ⬜ |
| 7.2 | AI-assisted developer workflows: CI (Continuous Integration), headless mode, sub-agents | Improve developer workflows | ⬜ |
| 7.3 | Debugging and operational issue resolution | Support debugging and operational issues | ⬜ |
| 7.R | Domain 7 review quiz | all D7 | ⬜ |

### Phase 8: Put it all together
Folder and overview: [lessons/8-final/](lessons/8-final/README.md)
| # | Lesson | Status |
|---|---|---|
| 8.1 | Capstone case study, part 1: discovery and design | ⬜ |
| 8.2 | Capstone case study, part 2: evals, governance, handoff doc | ⬜ |
| 8.3 | Mock exam 1 (63 questions, 120 min) | ⬜ |
| 8.4 | Mock exam 1 review: sort mistakes by domain and trap | ⬜ |
| 8.5 | Mock exam 2 (63 questions, 120 min) | ⬜ |
| 8.6 | Final weak-domain revision | ⬜ |

**Total: 49 one-hour sessions, about 10 weeks at 1 hour a day** (5 sessions a week).

---

## Learner notes
- Background at start: no Claude API, RAG, or production LLM experience.
- Study time: about 1 hour per session.
- Weak areas found so far: (to be filled after quizzes)

