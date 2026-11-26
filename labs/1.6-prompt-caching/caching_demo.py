"""Lab 1.6: see prompt caching hit and miss in the usage fields.

Request 1: static handbook first, breakpoint at its end  -> cache WRITE
Request 2: same prefix, different question              -> cache READ
Request 3: a timestamp placed BEFORE the handbook        -> cache MISS (new write)

Run:  python caching_demo.py
Needs: pip install anthropic, and ANTHROPIC_API_KEY set in your environment.
"""

import time

import anthropic

MODEL = "claude-haiku-5-5"
client = anthropic.Anthropic()

# A fake ~3,000-token handbook (well above the 512-token caching minimum on current models).
HANDBOOK = "\n".join(
    f"Section {i}: Employees accrue 2.08 days of annual leave per month worked. "
    f"Unused leave of up to 5 days may be carried over to the next year with manager approval. "
    f"Requests must be submitted in the HR portal at least 10 working days in advance."
    for i in range(1, 61)
)
INSTRUCTIONS = "You are an HR assistant. Answer in one sentence using only the handbook."


def ask(question, prefix_text=""):
    system = []
    if prefix_text:  # something that changes per request, placed FIRST (the mistake)
        system.append({"type": "text", "text": prefix_text})
    system += [
        {"type": "text", "text": INSTRUCTIONS},
        {"type": "text", "text": HANDBOOK, "cache_control": {"type": "ephemeral"}},
    ]
    start = time.perf_counter()
    r = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        output_config={"effort": "low"},
        system=system,
        messages=[{"role": "user", "content": question}],
    )
    secs = time.perf_counter() - start
    u = r.usage
    print(f"write={u.cache_creation_input_tokens:<5} read={u.cache_read_input_tokens:<5} "
          f"uncached_in={u.input_tokens:<4} {secs:4.2f}s | {question}")


print("1) first request (expect a cache write)")
ask("How many leave days do I get per month?")
print("2) same prefix, new question (expect a cache read)")
ask("Can I carry over unused leave?")
print("3) timestamp placed before the handbook (expect a miss: new write, no read)")
ask("How far in advance must I request leave?", prefix_text=f"Time: {time.time()}")
