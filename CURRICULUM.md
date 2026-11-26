# Curriculum and Progress

This is the master plan. Each lesson takes about **1 hour**. Do them in order.
The course is built from the official CCAR-P Exam Guide v1.0 (effective July 2026).

## Exam facts
| | |
|---|---|
| Questions | 63 (multiple-choice and multiple-response) |
| Time | 120 minutes (about 2 minutes per question) |
| Pass mark | 720 on a 100 to 1,000 scale |
| Fee | $175 USD, Pearson VUE |

## Domains and approximate question counts
| # | Domain | Weight | ~Questions |
|---|---|---|---|
| 1 | Solution Design & Architecture | 17% | 11 |
| 2 | Claude Models, Prompting & Context Engineering | 13% | 8 |
| 3 | Integration | 19% | 12 |
| 4 | Evaluation, Testing & Optimization | 16% | 10 |
| 5 | Governance, Safety & Risk Management | 14% | 9 |
| 6 | Stakeholder Communication & Lifecycle Management | 14% | 9 |
| 7 | Developer Productivity & Operational Enablement | 7% | 4 |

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
| Compliance afterthought | Handling PII, GDPR, HIPAA at the end instead of in the design |

## Lessons
| # | Lesson | Domain | Status |
|---|---|---|---|
| 00 | [How to use this course + setup](lessons/00-start-here.md) | - | ✅ |
| 01 | [What an LLM is, the Claude models, and choosing one](lessons/01-claude-models-and-selection.md) | D2 | ✅ |
| 02 | The Messages API: system prompts, roles, tokens, parameters | D2 | ⬜ |
| 03 | Prompt engineering: zero-shot, few-shot, chain-of-thought, XML, structured output | D2 | ⬜ |
| 04 | System prompts, templates and guardrails | D2/D5 | ⬜ |
| 05 | Context windows, token budgets, prompt caching, Skills | D2 | ⬜ |
| 06 | From business problem to AI solution; value pillars | D1 | ⬜ |
| 07 | Architecture patterns: augmented LLM, workflows, agents | D1 | ⬜ |
| 08 | Multi-agent orchestration and decomposition | D1 | ⬜ |
| 09 | Tool use and function calling | D3 | ⬜ |
| 10 | MCP vs. API vs. CLI vs. agent-to-agent | D3 | ⬜ |
| 11 | Security: authn/authz, least privilege, capability bloat | D3/D5 | ⬜ |
| 12 | RAG part 1: embeddings, chunking, indexing | D3 | ⬜ |
| 13 | RAG part 2: retrieval strategies, hybrid search, reranking | D3 | ⬜ |
| 14 | Progressive discovery vs. monolithic context; accuracy-latency trade-offs | D3 | ⬜ |
| 15 | Evaluation metrics and building eval datasets | D4 | ⬜ |
| 16 | Test methods: code-graded, LLM-as-judge, human review, A/B tests | D4 | ⬜ |
| 17 | Diagnosing failures: prompt, hallucination, retrieval, model mismatch | D4 | ⬜ |
| 18 | Cost and latency optimization; observability and logging | D3/D4 | ⬜ |
| 19 | Guardrails, prompt injection, failure modes | D5 | ⬜ |
| 20 | Human-in-the-loop, ethics: bias, fairness, transparency | D5 | ⬜ |
| 21 | Compliance: GDPR, HIPAA, FedRAMP for architects | D5 | ⬜ |
| 22 | Discovery, requirements, communicating trade-offs, SLAs | D6 | ⬜ |
| 23 | Architecture docs, handoff, lifecycle and iteration | D6 | ⬜ |
| 24 | Claude Code for teams: CLAUDE.md, permissions, MCP, hooks, CI | D7 | ⬜ |
| 25 | Capstone case study: end-to-end design of a real system | All | ⬜ |
| 26 | Mock exam 1 (63 questions) + review | All | ⬜ |
| 27 | Mock exam 2 (63 questions) + review | All | ⬜ |

At 1 hour per lesson that is about 28 sessions. Leave a week after lesson 25 for mocks and weak-domain review.

## Learner notes
- Background at start: no Claude API, RAG, or production LLM experience.
- Weak areas found so far: (to be filled after quizzes)
