import json
import os
from datetime import datetime
from itertools import count
from pathlib import Path

import httpx
from dotenv import load_dotenv


# One CLI process represents one conversation.
CONVERSATION_ID = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
CALL_INDEX = count(1)


def llm_call(messages: list, tools: list) -> dict:
    load_dotenv()
    base_url = os.getenv("LLM_BASE_URL", "").rstrip("/")
    model = os.getenv("LLM_MODEL")
    api_key = os.getenv("LLM_API_KEY")
    if not (base_url and model and api_key):
        raise SystemExit("Set LLM_BASE_URL, LLM_MODEL and LLM_API_KEY in .env.")

    body = {"model": model, "messages": messages, "tools": tools}
    response = httpx.post(
        f"{base_url}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json=body,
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
    capture_pair = os.getenv("CAPTURE_LLM") == "1"
    if capture_pair or os.getenv("CAPTURE_RESPONSES") == "1":
        save_exchange(body if capture_pair else None, data, api_key)
    return data


def save_exchange(request: dict | None, response: dict, api_key: str) -> None:
    """Save successful JSON bodies only. Never include HTTP headers."""
    output = Path(__file__).parent / "output" / CONVERSATION_ID
    index = f"{next(CALL_INDEX):03d}"
    message = response["choices"][0]["message"]
    kind = "tool-call" if message.get("tool_calls") else "reply"

    files = {}
    if request is not None:
        files[output / "requests" / f"{index}.json"] = request
    files[output / "responses" / f"{index}-{kind}.json"] = response

    secret = json.dumps(api_key, ensure_ascii=False)[1:-1]
    bodies = {path: json.dumps(data, indent=2, ensure_ascii=False) for path, data in files.items()}
    if any(secret in body for body in bodies.values()):
        print("Skipped capture: a body contains the API key.")
        return

    try:
        for path, body in bodies.items():
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as file:
                file.write(body + "\n")
            print(f"Saved: output/{CONVERSATION_ID}/{path.parent.name}/{path.name}")
    except OSError as exc:
        print(f"Could not finish capture: {exc}")
