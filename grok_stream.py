"""Stream Grok's answer token by token.

Usage:
    python grok_stream.py "Your question here"

Requires XAI_API_KEY in a .env file (see .env.example).
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "grok-4.7"


def main() -> None:
    load_dotenv()
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        sys.exit("Missing XAI_API_KEY. Copy .env.example to .env and add your key.")

    question = " ".join(sys.argv[1:]) or "Write a haiku about coding at midnight."

    client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are Grok, a helpful AI assistant."},
            {"role": "user", "content": question},
        ],
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
