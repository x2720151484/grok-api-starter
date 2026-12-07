# grok-api-starter

A minimal Python starter for building with the **Grok API** (xAI).
The Grok API is OpenAI-compatible, so this starter uses the official
`openai` Python SDK pointed at `https://api.x.ai/v1`.

一个极简的 Grok API（xAI）Python 入门项目：用 OpenAI 兼容的 SDK
调用 Grok 模型，包含普通对话和流式输出两个例子。

## Features

- `grok_chat.py` — ask Grok a single question from the command line
- `grok_stream.py` — stream the answer token by token
- `grok_conversation.py` — multi-turn chat in the terminal (remembers context)
- Configuration through a `.env` file (`XAI_API_KEY`)
- No API key in code, ever

## Setup

```bash
git clone https://github.com/x2720151484/grok-api-starter.git
cd grok-api-starter
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then put your key in .env
```

Get an API key from the [xAI Console](https://console.x.ai/).

## Usage

```bash
python grok_chat.py "Explain what an AI agent is in one sentence."
python grok_stream.py "Write a haiku about coding at midnight."
python grok_conversation.py   # interactive multi-turn chat
```

If no question is given, a friendly default prompt is used.

## Project layout

```
.
├── grok_chat.py      # one-shot chat completion
├── grok_stream.py    # streaming chat completion
├── grok_conversation.py  # multi-turn terminal chat
├── requirements.txt
├── .env.example      # copy to .env and add your XAI_API_KEY
└── README.md
```

## Roadmap

- [x] Multi-turn conversation in the terminal
- [ ] A tiny tool-calling example
- [ ] Notes from building with Grok (learning log)

## License

MIT
