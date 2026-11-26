# Lesson 01: What an LLM Is, the Claude Models, and How to Choose One

## 1. Goal and exam mapping
By the end of this lesson you can:
- explain what a large language model does, and what tokens are
- name the current Claude model tiers and what each is good at
- pick a model for a task by weighing **quality, speed, and cost**, and justify the choice

**Exam domain:** D2 Claude Models, Prompting & Context Engineering.
**Objective:** "Select appropriate Claude models based on trade-offs."
Also used in D1 (cost and SLA alignment) and D4 (cost-performance optimization).

---

## 2. Concepts in plain language

### 2.1 What an LLM does
A **large language model (LLM)** is a program trained on large amounts of text. You give it text
(the **prompt**) and it produces text back (the **completion** or **response**). It does this by
predicting the next piece of text, one piece at a time.

Two consequences matter for architects:
- The model only knows what it learned in training plus **what you put in the prompt**. It does not know
  your company's documents unless you send them (that is what RAG is for, Lessons 12 and 13).
- It can produce fluent, confident text that is wrong. This is called **hallucination**. Good
  architecture reduces it (grounding in documents, evals, human review).

### 2.2 Tokens
Models read and write **tokens**, not words. A token is a chunk of text, often part of a word.
A rough rule for English: **1 token is about 3/4 of a word**, so 1,000 words is about 1,300 tokens.

Tokens matter because:
- **Cost** is charged per token, priced per million tokens ("MTok"). Input and output have different
  prices. Output is usually about 5 times more expensive than input.
- **Latency** (response time) grows mostly with the number of **output** tokens, because they are
  produced one at a time.
- The **context window** is the maximum number of tokens the model can take in one request
  (prompt + conversation + documents).

### 2.3 Claude model tiers
Anthropic ships a family of models. The tiers trade intelligence against speed and price.
At time of writing ([models overview](https://docs.claude.com/en/docs/about-claude/models/overview)):

| Model | Best for | Speed | Price per MTok (input / output) |
|---|---|---|---|
| **Claude Haiku 5.5** | High-volume, latency-sensitive work: classification, extraction, routing | Fastest | from $0.10 / $0.50 |
| **Claude Sonnet 5.5** | Best balance of speed and intelligence; most production apps | Fast | $2 / $10 |
| **Claude Opus 5.5** | Long-running agentic coding, complex knowledge work. Anthropic's suggested default if unsure | Moderate | $4 / $20 |
| **Claude Fable 5.2** | The hardest reasoning and long-horizon agent tasks | Moderate | $8 / $40 |

All of these support text and image input, tool use, a 1M-token context window, and up to 128K output tokens.

> Versions and prices change often. **The exam tests the reasoning, not the price list.** Learn the
> pattern: smaller tier = faster and cheaper; larger tier = more capable and slower.

### 2.4 The selection trade-off
Picking a model means balancing three things:

```mermaid
flowchart LR
    Q[Quality needed<br/>how hard is the task?] --- D{Model choice}
    S[Speed needed<br/>latency SLA] --- D
    C[Cost budget<br/>volume x tokens x price] --- D
```

A practical method:
1. **Define what "good enough" means** for the task, with an evaluation set (examples with known
   correct answers). Lesson 15 covers this.
2. **Start with a capable model** to prove the task is solvable at all.
3. **Try cheaper/faster tiers** against the same evals. Use the cheapest one that still passes.
4. **Route different tasks to different models.** One application often uses several models.

What to avoid:
- "Always use the biggest model": wastes money and may break latency targets.
- "Always use the smallest model": may fail on quality. The exam calls this a **blunt instrument**.
- Choosing by feel without measurement: **vibes-based evaluation**.

### 2.5 Calculating cost
```
daily cost = requests per day x (input tokens x input price + output tokens x output price) / 1,000,000
```
Always compute it. Many exam scenarios hinge on a cost or latency number.

---

## 3. Real-world scenario

**ShopNest** is an online retailer with about 2 million customers. It wants to use Claude in its
customer-support system for three jobs:

| Job | Volume per day | Tokens in / out per request | Requirement |
|---|---|---|---|
| A. **Classify** each incoming ticket into one of 12 categories (refund, delivery, login...) | 200,000 | 500 / 20 | Under 1 second, very high volume |
| B. **Draft a reply** for an agent to review, using the ticket and policy snippets | 50,000 | 1,500 / 300 | Good tone and correct policy; agent waits a few seconds |
| C. **Review supplier contracts** for risky clauses, for the legal team | 200 | 60,000 / 3,000 | Accuracy matters most; can take minutes |

The CTO says: "Just use the best model for everything so we never have quality problems."
The CFO says: "Use the cheapest model for everything."

**Your task:** recommend a model for each job. Write your own answer before reading on.

---

## 4. Worked solution

### Step 1: Work out the cost of each option
Using the formula from 2.5 and the prices above:

**Job A: classification (200,000/day, 500 in, 20 out)**
- Haiku: 100M input x $0.10 + 4M output x $0.50 = $10 + $2 = **~$12/day**
- Sonnet: 100M x $2 + 4M x $10 = $200 + $40 = **$240/day**
- Opus: 100M x $4 + 4M x $20 = $400 + $80 = **$480/day**

**Job B: reply drafts (50,000/day, 1,500 in, 300 out)**
- Haiku: 75M x $0.10 + 15M x $0.50 = **~$15/day**
- Sonnet: 75M x $2 + 15M x $10 = **$300/day**
- Opus: 75M x $4 + 15M x $20 = **$600/day**

**Job C: contract review (200/day, 60,000 in, 3,000 out)**
- Opus: 12M x $4 + 0.6M x $20 = **$60/day**
- Fable: 12M x $8 + 0.6M x $40 = **$120/day**

### Step 2: Match each job to its need
- **Job A** is a simple, narrow task (pick 1 of 12 labels) at huge volume with a tight latency target.
  Small fast models handle classification well. **Choose Haiku.** Using Opus here would cost about
  40 times more for little or no quality gain, and would be slower.
- **Job B** needs good writing and correct policy use, and a person reviews the draft. **Choose
  Sonnet** as the starting point. Test Haiku on the same eval set too; if it passes the quality bar,
  you save about $285/day.
- **Job C** is low volume, high stakes, long documents, and time is not critical. Quality dominates.
  **Choose Opus** (start here) and measure. Move to Fable only if evals show Opus misses risky
  clauses. Even Fable costs only $120/day at this volume, so price is not the deciding factor.

### Step 3: Answer the CTO and CFO
- CTO's plan (Opus everywhere): about $480 + $600 + $60 = **$1,140/day**, and job A becomes slower.
- CFO's plan (Haiku everywhere): about $12 + $15 + small = cheap, but contract review quality is at risk.
  A missed liability clause could cost far more than the savings.
- **Recommended plan (route per job):** about $12 + $300 + $60 = **$372/day**, with each job meeting
  its quality and latency need.

### Step 4: Make it evidence-based
Before going live, build a small eval set for each job (for example, 300 labelled tickets for A,
100 reviewed reply drafts for B, 30 contracts with known risky clauses for C). Run candidate models
against them. The decision is made by the results, not by opinion. Re-run the evals whenever a new
model version comes out.

**Architect's summary sentence** (the kind you'd say to stakeholders):
> "We match each job to the smallest model that passes its quality bar. That saves about two-thirds
> of the cost of using the top model everywhere, meets the 1-second target for ticket routing, and
> keeps the strongest model where mistakes are expensive."

---

## 5. Hands-on (optional)
See [labs/01-model-comparison](../labs/01-model-comparison/README.md). It sends the same
classification prompt to two models and prints the answer, latency, tokens, and cost. You can read the
expected output there without running it.

---

## 6. Exam-style questions
Answer all of them before opening the answers.

**Q1.** A bank wants to extract 8 fields (name, amount, date...) from 1 million short forms per day.
Each form is about 400 tokens. Response must return in under 500 ms. Which approach is best?
- A. Use the most capable model so extraction errors are minimized.
- B. Use the fastest, lowest-cost tier and confirm its accuracy against a labelled sample of forms.
- C. Use a mid-tier model and truncate each form to 200 tokens to speed it up.
- D. Fine-tune a custom model before trying any existing model.

**Q2.** A team picked a model for a summarization feature because "the outputs looked great in our
demo." In production, users report missing key facts. What should the architect have done first?
- A. Picked a larger model from the start.
- B. Built an evaluation set with expected key facts and measured candidate models against it.
- C. Raised the temperature for more varied summaries.
- D. Added a disclaimer to every summary.

**Q3.** Which statement about tokens is correct?
- A. Latency depends mostly on the number of input tokens.
- B. Output tokens usually cost more than input tokens and drive most of the response time.
- C. One token is always exactly one word.
- D. The context window only limits output length.

**Q4.** An application has one hard task (multi-step legal reasoning, 1% of traffic) and one easy task
(intent detection, 99% of traffic). Costs are too high because everything runs on the top-tier model.
What is the best change?
- A. Move everything to the smallest model.
- B. Route intent detection to a small, fast model and keep the hard task on a capable model, validated by evals.
- C. Cut the system prompt in half for all requests.
- D. Cache the model's answers to legal questions and reuse them for all users.

**Q5. (Choose TWO.)** A product manager asks why you didn't simply choose the newest, largest model
for a real-time chat feature. Which TWO reasons are valid?
- A. Larger models tend to have higher latency, which may break the response-time SLA.
- B. Larger models cannot use tools.
- C. Cost per token is higher, and at high volume that adds up without a measured quality benefit.
- D. Larger models have smaller context windows.
- E. Larger models are not allowed in production.

**Q6.** A contract-analysis tool processes 50 documents a day. The legal team reports the current
mid-tier model misses about 8% of risky clauses on the eval set. Cost is not a concern at this volume.
What should the architect do first?
- A. Test a more capable model against the same eval set.
- B. Switch to the smallest model to reduce latency.
- C. Ask users to review every document manually and stop using AI.
- D. Increase max output tokens.

<details>
<summary><b>Answers and explanations</b></summary>

**Q1: B.** Extraction of fixed fields is a narrow task. At 1M/day with a 500 ms limit, the fast,
low-cost tier fits, and you **verify** it with labelled samples (rule 6, evidence).
A is a blunt instrument: likely too slow and expensive with no proven need.
C is a blunt instrument: truncation can drop the fields you need.
D is over-engineering: try existing models first.

**Q2: B.** The choice was made on impressions. A measured eval set would have caught missing facts.
A assumes the model tier is the cause without evidence (wrong layer, maybe the prompt is the problem).
C has nothing to do with missing facts. D hides the problem instead of fixing it.

**Q3: B.** Output tokens are generated one by one, so they drive latency, and they are priced higher.
A is wrong (input affects latency less). C is wrong (about 3/4 of a word on average).
D is wrong (the context window limits the whole request).

**Q4: B.** Routing by task difficulty is the structural fix (rule 3).
A is a blunt instrument that will hurt the legal task. C may remove needed instructions.
D is unsafe and incorrect: legal answers depend on each user's facts.

**Q5: A and C.** Latency and cost are the real trade-offs. B, D, and E are factually false.

**Q6: A.** The failing component is model capability on a hard task, the volume is low, and cost is
not a concern. Test a stronger model against the same evals (rules 1 and 6).
B makes quality worse. C overreacts. D does not address missed clauses.

</details>

---

## 7. Key takeaways
- An LLM predicts text from the prompt. It only knows its training plus what you send.
- Tokens drive cost, latency, and context limits. Output tokens cost more and are slower.
- Tiers: Haiku (fast, cheap, high volume), Sonnet (balanced), Opus (complex work), Fable (hardest reasoning).
- Pick the **smallest model that passes your eval** for each task.
- **Route** different tasks to different models instead of one model for everything.
- Always compute cost: volume x tokens x price.
- "Biggest everywhere" and "smallest everywhere" are both blunt instruments.

## 8. Sources
- [Claude models overview](https://docs.claude.com/en/docs/about-claude/models/overview)
- [Choosing a model](https://docs.claude.com/en/docs/about-claude/models/choosing-a-model)
- [Pricing](https://docs.claude.com/en/docs/about-claude/pricing)

Next: Lesson 02, The Messages API (coming next session).
