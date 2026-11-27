# Lesson 0: How to Use This Course

## Who this is for
You want to pass CCAR-P (Claude Certified Architect – Professional), and you may be starting from zero. That's fine. Every term is explained
the first time it appears.

## What the exam tests
CCAR-P does not ask you to write code from memory. It gives you a **situation** ("a company has this
problem, these constraints") and asks for the **best architectural decision**. Usually two or more
answers sound reasonable. One fits the constraints best.

So this course teaches you to make decisions, with each concept tied to a scenario.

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
| **API** | Application Programming Interface | A defined way for one program to call another. Your code calls Claude through the Claude API. |
| **CCAR-P** | Claude Certified Architect – Professional | The Anthropic certification this course prepares you for. |

All terms: [GLOSSARY.md](../GLOSSARY.md)

Next: [Lesson 1.1](1-domain2-models-prompting/1.1-claude-models-and-selection.md)
