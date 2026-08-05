from __future__ import annotations

import json
from typing import Any
from openai import OpenAI


class LLMService:
    def __init__(self, api_key: str | None, model: str):
        self.api_key = api_key
        self.model = model
        self.client = OpenAI(api_key=api_key) if api_key else None

    @property
    def enabled(self) -> bool:
        return self.client is not None

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        if not self.client:
            raise RuntimeError("LLM client is not configured")
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.choices[0].message.content or ""

    def tool_call(
        self,
        system_prompt: str,
        user_prompt: str,
        tools: list[dict[str, Any]],
        tool_executor,
    ) -> dict[str, Any]:
        if not self.client:
            raise RuntimeError("LLM client is not configured")

        first = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            tools=tools,
            tool_choice="auto",
        )

        message = first.choices[0].message
        tool_calls = message.tool_calls or []

        if not tool_calls:
            return {"final_text": message.content or "", "tool_result": None}

        call = tool_calls[0]
        args = json.loads(call.function.arguments or "{}")
        tool_result = tool_executor(call.function.name, args)

        second = self.client.chat.completions.create(
            model=self.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
                {
                    "role": "assistant",
                    "tool_calls": [
                        {
                            "id": call.id,
                            "type": "function",
                            "function": {
                                "name": call.function.name,
                                "arguments": call.function.arguments,
                            },
                        }
                    ],
                },
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(tool_result),
                },
            ],
        )

        return {
            "final_text": second.choices[0].message.content or "",
            "tool_result": tool_result,
        }
