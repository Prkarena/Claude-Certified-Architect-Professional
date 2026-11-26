# Lab 1.2: A Stateless Chat, Seen From the Inside

Goes with [Lesson 1.2](../../lessons/1-domain2-models-prompting/1.2-messages-api.md).

## Run it (optional)
```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key"
python chat.py
```

## Example session
Your wording and numbers will differ.
```
You: I want to go to Japan in spring.
TravelMate: Great choice! Late March to early April is cherry blossom season...
  [stop_reason=end_turn  input_tokens=38  output_tokens=96  turns_in_history=2]

You: Which city should I start in?
TravelMate: Start in Tokyo. It has the most international flights...
  [stop_reason=end_turn  input_tokens=151  output_tokens=88  turns_in_history=4]

You: How many days there?
TravelMate: Three to four days in Tokyo covers the highlights...
  [stop_reason=end_turn  input_tokens=255  output_tokens=74  turns_in_history=6]
```

## What to notice
- **`input_tokens` grows every turn** (38, 151, 255) because the whole history is resent. That is
  statelessness in numbers, and why long chats get expensive.
- Claude answered "which city" correctly only because turn 1 was sent again.
- Text appears word by word thanks to streaming.

## Try this
1. Change `messages=history` to `messages=[history[-1]]` (only the latest message). Ask a follow-up
   question. The bot "forgets", which is TravelMate's complaint 1.
2. Set `max_tokens=20` and ask for a 5-day itinerary. You'll see `stop_reason=max_tokens` and a cut-off
   answer, which is complaint 2.
