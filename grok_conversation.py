"""Multi-turn conversation with Grok in the terminal.

Usage:
    python grok_conversation.py

Type your messages and press Enter. Type 'quit', 'exit' or Ctrl-D to end.
The full conversation history is kept in memory and sent with each request,
so Grok remembers what you said earlier in the session.

Requires XAI_API_KEY in a .env file (see .env.example).
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "grok-4.7"
SYSTEM_PROMPT = "You are Grok, a helpful AI assistant."


def main() -> None:
    load_dotenv()
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        sys.exit("Missing XAI_API_KEY. Copy .env.example to .env and add your key.")

    client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("Chatting with Grok. Type 'quit' to end.\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if user_input.lower() in {"quit", "exit"}:
            print("Bye!")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(model=MODEL, messages=messages)
        reply = response.choices[0].message.content
        print(f"Grok: {reply}\n")
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
