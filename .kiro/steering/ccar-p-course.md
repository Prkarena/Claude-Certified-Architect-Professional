---
inclusion: always
---

# CCAR-P Course Project: Requirements and Working Rules

This workspace is a shareable, self-study course for the **Claude Certified Architect – Professional (CCAR-P)** exam. Read this file and `CURRICULUM.md` at the start of every session before doing anything else.

## The learner
- Starting from zero: no prior Claude API, production LLM, RAG, or Claude Code experience.
- Time budget: about 1 hour per study session. Each lesson must fit in ~1 hour (reading + exercises).
- Goal: pass CCAR-P (63 questions, 120 min, pass 720/1000) and actually understand the material.

## What we are building
A Git repo that anyone can clone and learn from **just by reading, in order**. No prior knowledge assumed. No dependence on chat history.

## Rules for every lesson
Each lesson file lives at `lessons/NN-short-name.md` and has these sections, in this order:
1. **Goal and exam mapping**: what you'll learn, which domain/objective from the official guide it covers.
2. **Concepts in plain language**: short explanations, define every term the first time it appears, small diagrams (mermaid) where they help.
3. **Real-world scenario**: a concrete company problem (named fictional company, real numbers like tokens, latency, cost, users).
4. **Worked solution**: step-by-step architect reasoning, the options considered, the trade-offs, the final decision and why.
5. **Hands-on** (when useful): small runnable Python using the official `anthropic` SDK, in `labs/NN-.../`. Must also be understandable without running it (show expected output).
6. **Exam-style questions**: 5 to 8 scenario questions in CCAR-P style. Answers in a collapsible `<details>` block, with why the right answer is right and which trap each wrong answer is (use the trap names in `CURRICULUM.md`).
7. **Key takeaways**: 5 to 8 bullets for revision.
8. **Sources**: links to official Anthropic docs used.

## Quality rules
- Accuracy first. When stating facts about Claude models, pricing, limits, or API features, verify against current official docs (docs.claude.com / anthropic.com) with web search. Prefer describing durable concepts over version numbers that change; when numbers are used, say "at time of writing" and link the source.
- Plain, simple English. Short sentences. The reader is a beginner.
- Do not copy the exam guide's sample questions as practice questions; write original ones. Never claim questions are from the real exam.
- Do not copy third-party content verbatim; the cloned reference repo in `reference/` is for reading only (it is git-ignored).
- After finishing a lesson, update the progress table in `CURRICULUM.md`.

## Session workflow
1. Read `CURRICULUM.md`, find the next unchecked lesson.
2. Write the lesson (and lab if planned).
3. Update progress in `CURRICULUM.md`.
4. Ask the learner to read it, answer the questions, and report their score or doubts. Use their weak spots to adjust later lessons.
