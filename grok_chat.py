"""Ask Grok a single question from the command line.

Usage:
    python grok_chat.py "Your question here"

Requires XAI_API_KEY in a .env file (see .env.example).
The Grok API is OpenAI-compatible, so we use the openai SDK
with base_url set to https://api.x.ai/v1.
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

    question = " ".join(sys.argv[1:]) or "Say hello and introduce yourself in one sentence."

    client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are Grok, a helpful AI assistant."},
            {"role": "user", "content": question},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
