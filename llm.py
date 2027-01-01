import json
import os
from datetime import datetime
from pathlib import Path

import httpx
from dotenv import load_dotenv


# One CLI process represents one conversation.
CONVERSATION_ID = datetime.now().strftime("%Y%m%d-%H%M%S-%f")


def llm_call(messages: list, tools: list) -> dict:
    load_dotenv()
    base_url = os.getenv("LLM_BASE_URL", "").rstrip("/")
    model = os.getenv("LLM_MODEL")
    api_key = os.getenv("LLM_API_KEY")
    if not (base_url and model and api_key):
        raise SystemExit("Set LLM_BASE_URL, LLM_MODEL and LLM_API_KEY in .env.")

    response = httpx.post(
        f"{base_url}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={"model": model, "messages": messages, "tools": tools},
        timeout=60,
    )
    if response.is_error:
        stage = "tool result" if messages[-1]["role"] == "tool" else "initial request"
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        error = payload.get("error") if isinstance(payload, dict) else None
        error = error if isinstance(error, dict) else {}
        # Avoid dumping headers, prompts, or the raw error body.
        details = " | ".join(
            f"{key}={error[key]}" for key in ("code", "param", "message") if error.get(key)
        )
        details = details.replace(api_key, "[redacted]")[:500]
        raise SystemExit(f"HTTP {response.status_code} ({stage}): {details or response.reason_phrase}")

    response.raise_for_status()
    data = response.json()
    if os.getenv("CAPTURE_RESPONSES") == "1":
        save_response(data, api_key)
    return data


def save_response(data: dict, api_key: str) -> None:
    """Write successful response bodies only. Never save HTTP headers."""
    output = Path(__file__).parent / "output" / CONVERSATION_ID
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    kind = "tool-call" if data["choices"][0]["message"].get("tool_calls") else "reply"
    path = output / f"{stamp}-{kind}.json"
    body = json.dumps(data, indent=2, ensure_ascii=False)
    if json.dumps(api_key, ensure_ascii=False)[1:-1] in body:
        print("Skipped capture: response contains the API key.")
        return
    try:
        output.mkdir(mode=0o700, parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as file:
            file.write(body + "\n")
        print(f"Saved response: output/{CONVERSATION_ID}/{path.name}")
    except OSError as exc:
        print(f"Could not save response: {exc}")
