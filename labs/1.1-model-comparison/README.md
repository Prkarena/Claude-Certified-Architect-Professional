# Lab 01: Compare Two Models on the Same Task

Goes with [Lesson 1.1](../../lessons/1-domain2-models-prompting/1.1-claude-models-and-selection.md).

## What it does
Sends 3 support tickets to a small model (Haiku) and a mid-tier model (Sonnet), with the same
instructions, and prints the category, response time, tokens, and cost for each.

## Run it (optional)
```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key"
python compare_models.py
```
Total cost is a fraction of a cent.

## Example output
Your timings and exact token counts will differ. The shape is what matters.
```
=== claude-haiku-5-5 ===
delivery            0.41s  in=78   out=2   cost=$0.000009  | My parcel was supposed to arrive Monday and i
refund              0.38s  in=80   out=2   cost=$0.000009  | I was charged twice for order #5521, please r
product_question    0.40s  in=75   out=3   cost=$0.000009  | Does the blue jacket come in size XL?

=== claude-sonnet-5-5 ===
delivery            0.92s  in=78   out=2   cost=$0.000176  | My parcel was supposed to arrive Monday and i
refund              0.88s  in=80   out=2   cost=$0.000180  | I was charged twice for order #5521, please r
product_question    0.95s  in=75   out=3   cost=$0.000180  | Does the blue jacket come in size XL?
```

## What to notice
- `out` may be higher than shown if the model decides to think first. Thinking tokens are billed as
  output. The script sets low effort so the model usually skips thinking on simple tasks (Lesson 1.2).
- Both models give the **same labels** on this simple task.
- The small model is about **2x faster** and about **20x cheaper** per request here.
- So for ShopNest's job A (classification), the small model is the right pick, **as long as** it keeps
  matching on a larger labelled set. Three tickets are a demo, not an eval. Lesson 4.2 shows how to
  build a proper one.

## Try this
Add a tricky ticket such as *"I can't log in to request my refund"* (two possible categories).
Do the models disagree? That's the kind of edge case an eval set must include.
