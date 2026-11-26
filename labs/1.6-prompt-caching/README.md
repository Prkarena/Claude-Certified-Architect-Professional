# Lab 1.6: Watch Prompt Caching Hit and Miss

Goes with [Lesson 1.6](../../lessons/1-domain2-models-prompting/1.6-prompt-reuse-caching-skills.md).

## Run it (optional)
```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key"
python caching_demo.py
```
Costs well under one cent.

## Example output
Exact numbers and timings will differ.
```
1) first request (expect a cache write)
write=3215  read=0     uncached_in=14   0.92s | How many leave days do I get per month?
2) same prefix, new question (expect a cache read)
write=0     read=3215  uncached_in=13   0.55s | Can I carry over unused leave?
3) timestamp placed before the handbook (expect a miss: new write, no read)
write=3229  read=0     uncached_in=15   0.95s | How far in advance must I request leave?
```

## What to notice
- Request 2 reads ~3,200 tokens from cache: billed at a small fraction of the input price, and faster.
- Request 3 has the **same handbook**, but a timestamp before it changes the prefix, so the cache misses
  and a new (more expensive) write happens. This is PeopleFirst's bug from the lesson.
- Only the short question is processed as normal input on a hit.

## Try this
Move the timestamp to the **user message** instead (`content=f"Time: ... {question}"`) and run again.
Request 3 should now be a cache read.
