"""Lab 01: send the same ticket-classification prompt to two Claude models
and compare answer, latency, token usage, and cost.

Run:  python compare_models.py
Needs: pip install anthropic, and ANTHROPIC_API_KEY set in your environment.
"""

import time

import anthropic

# Prices in USD per million tokens (input, output), at time of writing.
# Check https://docs.claude.com/en/docs/about-claude/pricing before relying on them.
MODELS = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
}

CATEGORIES = "refund, delivery, login, payment, product_question, other"

SYSTEM = (
    "You classify customer-support tickets for an online store. "
    f"Reply with exactly one category from this list and nothing else: {CATEGORIES}."
)

TICKETS = [
    "My parcel was supposed to arrive Monday and it's Thursday now. Where is it?",
    "I was charged twice for order #5521, please return one payment.",
    "Does the blue jacket come in size XL?",
]

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

for model, (price_in, price_out) in MODELS.items():
    print(f"\n=== {model} ===")
    for ticket in TICKETS:
        start = time.perf_counter()
        response = client.messages.create(
            model=model,
            max_tokens=10,
            system=SYSTEM,
            messages=[{"role": "user", "content": ticket}],
        )
        seconds = time.perf_counter() - start

        usage = response.usage
        cost = (usage.input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000
        label = response.content[0].text.strip()
        print(
            f"{label:<18} {seconds:5.2f}s  in={usage.input_tokens:<4} "
            f"out={usage.output_tokens:<3} cost=${cost:.6f}  | {ticket[:45]}"
        )
