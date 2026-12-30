import json
import os

import httpx
from dotenv import load_dotenv

load_dotenv()

base_url = os.getenv("LLM_BASE_URL", "").rstrip("/")
model = os.getenv("LLM_MODEL")
api_key = os.getenv("LLM_API_KEY")
if not (base_url and model and api_key):
    raise SystemExit("Set LLM_BASE_URL, LLM_MODEL and LLM_API_KEY in .env before running.")

body = {
    "model": model,
    "messages": [{"role": "user", "content": "Reply with just Hello."}],
}
print("Request body:", json.dumps(body, indent=2))

response = httpx.post(
    f"{base_url}/chat/completions",
    headers={"Authorization": f"Bearer {api_key}"},
    json=body,
    timeout=60,
)
print("HTTP status:", response.status_code)
response.raise_for_status()
print("Response body:", json.dumps(response.json(), indent=2, ensure_ascii=False))
