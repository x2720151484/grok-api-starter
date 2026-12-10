"""Let Grok call a local tool (a calculator) and use the result.

Tool calling in three steps:
    1. Describe the tool to Grok (name, description, parameters).
    2. Grok replies with a tool call instead of text; we run the
       function ourselves — the API never executes our code.
    3. We send the result back and Grok writes the final answer.

Usage:
    python grok_tool_calling.py "What is 1234 * 5678 + 90?"

Requires XAI_API_KEY in a .env file (see .env.example).
The Grok API is OpenAI-compatible, so we use the openai SDK
with base_url set to https://api.x.ai/v1.
"""

import ast
import json
import operator
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "grok-4.7"

# --- The tool itself -------------------------------------------------------
# A tiny safe calculator: only numbers and + - * / ( ) are allowed,
# evaluated by walking the syntax tree instead of using eval().

_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}


def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.operand))
    raise ValueError("Only numbers and + - * / ( ) are supported.")


def calculate(expression: str) -> str:
    """Evaluate an arithmetic expression and return the result as text."""
    try:
        return str(_eval(ast.parse(expression, mode="eval")))
    except Exception as exc:  # tell Grok what went wrong; it can retry
        return f"Error: {exc}"


# --- How the tool is described to Grok -------------------------------------

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate an arithmetic expression, e.g. '1234 * 5678 + 90'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The expression to evaluate, using + - * / and parentheses.",
                    }
                },
                "required": ["expression"],
            },
        },
    }
]

TOOL_FUNCTIONS = {"calculate": calculate}


def main() -> None:
    load_dotenv()
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        sys.exit("Missing XAI_API_KEY. Copy .env.example to .env and add your key.")

    question = " ".join(sys.argv[1:]) or "What is 1234 * 5678 + 90?"

    client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
    messages = [
        {"role": "system", "content": "You are Grok, a helpful AI assistant. Use the calculate tool for arithmetic."},
        {"role": "user", "content": question},
    ]

    # Step 1+2: ask, and run any tool calls Grok requests (loop in case
    # it needs the tool more than once).
    while True:
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOLS
        )
        message = response.choices[0].message
        if not message.tool_calls:
            print(message.content)
            return

        messages.append(message)
        for tool_call in message.tool_calls:
            name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            result = TOOL_FUNCTIONS[name](**arguments)
            print(f"[tool] {name}({arguments}) -> {result}")
            # Step 3: hand the result back, tagged with the call's id.
            messages.append(
                {"role": "tool", "tool_call_id": tool_call.id, "content": result}
            )


if __name__ == "__main__":
    main()
