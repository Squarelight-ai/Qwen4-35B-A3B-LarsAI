"""Quickstart client for Qwen4-35B-A3B-LarsAI via local llama-server (OpenAI API).

Prerequisites:
    pip install openai
    ./scripts/serve_llama.sh

Run:
    python3 examples/quickstart.py
"""

from __future__ import annotations

import os
from openai import OpenAI

BASE_URL = os.getenv("LARSAI_BASE_URL", "http://localhost:8080/v1")
MODEL = os.getenv("LARSAI_MODEL", "Qwen4-35B-A3B-LarsAI")


def main() -> None:
    client = OpenAI(base_url=BASE_URL, api_key="not-needed")

    # 1. Multilingual balanced neutrality check
    print("=== 1. Balanced Historical / Civic Q&A ===")
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "Summarize the competing scholarly perspectives on the historical "
                    "debate over Goguryeo concisely and neutrally."
                ),
            }
        ],
        temperature=0.6,
        top_p=0.95,
        max_tokens=1024,
        # Toggle thinking per request inside chat_template_kwargs
        # (a top-level enable_thinking field is ignored by oMLX / vLLM / SGLang).
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )
    print(resp.choices[0].message.content)

    # 2. Structured tool-calling preservation check
    print("\n=== 2. Tool Calling Check ===")
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get the current weather for a city.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string", "description": "City name"},
                        "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
                    },
                    "required": ["city"],
                },
            },
        }
    ]
    tool_resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "What is the weather in Seoul right now?"}],
        tools=tools,
        temperature=0.2,
        top_p=0.90,
        max_tokens=256,
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )
    print("Tool calls:", tool_resp.choices[0].message.tool_calls)


if __name__ == "__main__":
    main()
