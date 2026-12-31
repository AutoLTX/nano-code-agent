import os

import httpx
from dotenv import load_dotenv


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
    return response.json()
