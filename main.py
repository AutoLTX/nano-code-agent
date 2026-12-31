import json

from llm import llm_call
from tools import TOOL_HANDLERS, TOOLS


def execute_tool(call: dict) -> str:
    if call["type"] != "function":
        return "Error: unsupported tool type."

    function = call["function"]
    handler = TOOL_HANDLERS.get(function["name"])
    if handler is None:
        return "Error: unknown tool."

    try:
        arguments = json.loads(function["arguments"])
        return handler(**arguments)
    except (json.JSONDecodeError, TypeError):
        return "Error: invalid tool arguments."


def agent_loop(task: str) -> str:
    messages = [{"role": "user", "content": task}]

    while True:
        choice = llm_call(messages, TOOLS)["choices"][0]
        message = choice["message"]
        if choice["finish_reason"] not in ("stop", "tool_calls"):
            return f"Generation interrupted: {choice['finish_reason']}"
        if not message.get("tool_calls"):
            return message.get("refusal") or message.get("content") or "(no response)"

        messages.append(message)
        for call in message["tool_calls"]:
            result = execute_tool(call)
            print(f"Tool result ({call['id']}): {result}")
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": result,
            })


if __name__ == "__main__":
    task = input("You > ").strip()
    if task:
        print("Assistant >", agent_loop(task))
