# Lesson 0: How to Use This Course

## Who this is for
You want to pass CCAR-P (Claude Certified Architect – Professional), and you may be starting from zero. That's fine. Every term is explained
the first time it appears.

## What the exam tests
CCAR-P does not ask you to write code from memory. It gives you a **situation** ("a company has this
problem, these constraints") and asks for the **best architectural decision**. Usually two or more
answers sound reasonable. One fits the constraints best.

So this course teaches you to make decisions, with each concept tied to a scenario.

## The course at a glance
You learn the exam's 7 domains one at a time, **base first**. Each phase uses what the earlier phases
taught you, so the order is different from the exam's 1-to-7 numbering.

```mermaid
flowchart TD
    START(["🚀 Start here<br/>no experience needed"])

    subgraph P1["Phase 1 · Domain 2 · Models, Prompting & Context · 13%"]
        direction LR
        P1a["1.1 Choosing a model"] --> P1b["1.2 Messages API"] --> P1c["1.3 Prompting techniques"]
        P1c --> P1d["1.4 System prompts & guardrails"] --> P1e["1.5 Context & tokens"] --> P1f["1.6 Caching & Skills"]
    end

    subgraph P2["Phase 2 · Domain 3 · Integration · 19%"]
        direction LR
        P2a["2.1 Tool use"] --> P2b["2.2 MCP vs API vs agents"] --> P2c["2.3 Capability bloat"]
        P2c --> P2d["2.4 Auth gaps"] --> P2e["2.5-2.6 RAG"] --> P2f["2.7-2.9 Context strategy,<br/>trade-offs, observability"]
    end

    subgraph P3["Phase 3 · Domain 1 · Solution Design · 17%"]
        direction LR
        P3a["3.1 Business problem<br/>to solution"] --> P3b["3.2 End-to-end design"] --> P3c["3.3 Patterns:<br/>workflow vs agent"]
        P3c --> P3d["3.4 Multi-agent"] --> P3e["3.5 Decomposition"]
    end

    subgraph P4["Phase 4 · Domain 4 · Evaluation & Optimization · 16%"]
        direction LR
        P4a["4.1 Metrics"] --> P4b["4.2 Eval datasets"] --> P4c["4.3 A/B tests"]
        P4c --> P4d["4.4 Diagnosing failures"] --> P4e["4.5 Cost & latency"] --> P4f["4.6 Monitoring"]
    end

    subgraph P5["Phase 5 · Domain 5 · Governance & Safety · 14%"]
        direction LR
        P5a["5.1 Failure modes"] --> P5b["5.2 Guardrails"] --> P5c["5.3 Human review"]
        P5c --> P5d["5.4 GDPR · HIPAA · FedRAMP"] --> P5e["5.5 Ethics & bias"]
    end

    subgraph P6["Phase 6 · Domain 6 · Stakeholders & Lifecycle · 14%"]
        direction LR
        P6a["6.1 Discovery"] --> P6b["6.2 Explaining trade-offs"] --> P6c["6.3 SLAs & expectations"]
        P6c --> P6d["6.4 Architecture docs"] --> P6e["6.5 Lifecycle"]
    end

    subgraph P7["Phase 7 · Domain 7 · Developer Productivity · 7%"]
        direction LR
        P7a["7.1 Claude Code for teams"] --> P7b["7.2 Dev workflows & CI"] --> P7c["7.3 Debugging"]
    end

    subgraph P8["Phase 8 · Put it all together"]
        direction LR
        P8a["8.1-8.2 Capstone project"] --> P8b["8.3-8.5 Two full mock exams"] --> P8c["8.6 Final revision"]
    end

    GOAL(["🏆 Ready for CCAR-P<br/>63 questions · 120 min · pass 720/1000"])

    START --> P1
    P1 -- "you can talk to Claude well" --> P2
    P2 -- "you can connect Claude to systems & data" --> P3
    P3 -- "you can design whole solutions" --> P4
    P4 -- "you can prove they work" --> P5
    P5 -- "you can make them safe & compliant" --> P6
    P6 -- "you can deliver them with people" --> P7
    P7 -- "you can enable engineering teams" --> P8
    P8 --> GOAL

    style P1 fill:#dbeafe,stroke:#1d4ed8,color:#000
    style P2 fill:#dcfce7,stroke:#15803d,color:#000
    style P3 fill:#fef9c3,stroke:#a16207,color:#000
    style P4 fill:#ffedd5,stroke:#c2410c,color:#000
    style P5 fill:#fee2e2,stroke:#b91c1c,color:#000
    style P6 fill:#fce7f3,stroke:#be185d,color:#000
    style P7 fill:#e0f2fe,stroke:#0369a1,color:#000
    style P8 fill:#ede9fe,stroke:#6d28d9,color:#000
```

### What you can do after each phase
| Phase | Domain (exam weight) | After this phase you can... | Lessons |
|---|---|---|---|
| 1 | D2 Models, Prompting & Context (13%) | pick the right Claude model, write reliable prompts, keep cost and tokens under control | 6 + quiz |
| 2 | D3 Integration (19%) | connect Claude to tools, data and other systems securely, and build RAG (Retrieval-Augmented Generation) search over company documents | 9 + quiz |
| 3 | D1 Solution Design (17%) | turn a business problem into a complete design and choose between a simple workflow and an agent | 5 + quiz |
| 4 | D4 Evaluation & Optimization (16%) | measure quality with test sets, find the real cause of failures, and cut cost and latency | 6 + quiz |
| 5 | D5 Governance & Safety (14%) | add guardrails and human review, and design for privacy laws and fairness | 5 + quiz |
| 6 | D6 Stakeholders & Lifecycle (14%) | gather requirements, explain trade-offs to non-technical people, agree on an SLA (Service Level Agreement), document and hand over | 5 + quiz |
| 7 | D7 Developer Productivity (7%) | set up Claude Code for a team and use it in daily development and debugging | 3 + quiz |
| 8 | All domains | design one system end to end and pass two timed mock exams | 6 |

About 49 one-hour sessions, roughly 10 weeks at 5 sessions a week. Full details and progress are in
[CURRICULUM.md](../CURRICULUM.md).

## How to study each lesson (about 1 hour)
| Time | Do this |
|---|---|
| 20 min | Read Concepts |
| 15 min | Read the Scenario. Before reading the Worked Solution, write your own answer in 2 to 3 lines |
| 10 min | Compare with the Worked Solution |
| 15 min | Answer the exam questions **before** opening the answers. Note your score |

Keep a file called `my-notes.md` with every question you got wrong and why. Re-read it before the exam.

## Optional setup for the labs
The labs let you see real behaviour. They are optional; each lab shows its expected output, so you can
learn by reading alone.

1. Install Python 3.10 or newer.
2. Create an API (Application Programming Interface) key at [console.anthropic.com](https://console.anthropic.com) (paid usage; labs cost cents).
3. In a terminal:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install anthropic
   export ANTHROPIC_API_KEY="your-key"   # never commit this
   ```

## The 6 rules
Read the "How to think on this exam" section in [CURRICULUM.md](../CURRICULUM.md). Every lesson
comes back to those rules.


---

## 9. Abbreviations used in this lesson
| Short form | Full form | What it means |
|---|---|---|
| **A/B** | two-version comparison | Comparing two versions (A and B) on real or test traffic to see which performs better (Lesson 4.3). |
| **API** | Application Programming Interface | A defined way for one program to call another. Your code calls Claude through the Claude API. |
| **CCAR-P** | Claude Certified Architect – Professional | The Anthropic certification this course prepares you for. |
| **CI** | Continuous Integration | Automatically building and testing code every time someone changes it. |
| **D1 to D7** | Domain 1 to Domain 7 | The seven content areas of the CCAR-P exam, e.g. D2 = Claude Models, Prompting & Context Engineering. See CURRICULUM.md. |
| **FedRAMP** | Federal Risk and Authorization Management Program | US government security approval for cloud services used by federal agencies (Lesson 5.4). |
| **GDPR** | General Data Protection Regulation | The European Union's law on personal data: consent, minimisation, the right to erasure, and more (Lesson 5.4). |
| **HIPAA** | Health Insurance Portability and Accountability Act | US law protecting patients' health information (Lesson 5.4). |
| **MCP** | Model Context Protocol | An open standard for connecting AI models to tools and data sources (Lesson 2.2). |
| **RAG** | Retrieval-Augmented Generation | Looking up relevant documents first and giving them to the model, so it answers from your data instead of memory. |
| **SLA** | Service Level Agreement | A promise about service quality, e.g. '95% of answers in under 2 seconds' or '99.9% uptime'. Breaking it can have business or contract consequences. |

All terms: [GLOSSARY.md](../GLOSSARY.md)

Next: [Lesson 1.1](1-domain2-models-prompting/1.1-claude-models-and-selection.md)
