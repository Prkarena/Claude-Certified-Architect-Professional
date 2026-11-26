"""Lab 1.2: a minimal command-line chat that shows how the Messages API works.

- keeps conversation history itself (the API is stateless)
- streams the answer so text appears immediately
- prints stop_reason and token usage after every turn

Run:  python chat.py      (type 'quit' to exit)
Needs: pip install anthropic, and ANTHROPIC_API_KEY set in your environment.
"""

import anthropic

MODEL = "claude-haiku-5-5"
SYSTEM = "You are TravelMate, a friendly travel assistant. Keep answers under 120 words."

client = anthropic.Anthropic()
history = []  # our app owns the memory

while True:
    user_text = input("\nYou: ").strip()
    if user_text.lower() in {"quit", "exit"}:
        break

    history.append({"role": "user", "content": user_text})

    print("TravelMate: ", end="", flush=True)
    with client.messages.stream(
        model=MODEL,
        max_tokens=2000,                   # a ceiling; length is controlled by the system prompt
        output_config={"effort": "low"},   # simple chat: favour speed
        system=SYSTEM,
        messages=history,                  # the FULL conversation, every time
    ) as stream:
        for text in stream.text_stream:    # only text arrives here, not thinking
            print(text, end="", flush=True)
        final = stream.get_final_message()

    # Store Claude's reply exactly as received so the next turn includes it.
    history.append({"role": "assistant", "content": final.content})

    u = final.usage
    print(f"\n  [stop_reason={final.stop_reason}  input_tokens={u.input_tokens}  "
          f"output_tokens={u.output_tokens}  turns_in_history={len(history)}]")
