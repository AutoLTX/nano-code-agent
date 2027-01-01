# nano-code-agent

A small Python CLI for learning how a coding agent works. It keeps conversation history in memory, sends messages to a Chat Completions endpoint, and returns tool results to the model until it answers.

The only tool currently accepts `ls`. It runs `/bin/ls` directly and sends visible file and directory names to the model. Run it in a directory whose entry names you are comfortable sharing.

## Quick start

Install [uv](https://docs.astral.sh/uv/) and run these commands from the repository root:

```sh
uv sync --locked
cp -n .env.example .env
```

Set `LLM_MODEL` and `LLM_API_KEY` in your local `.env`. Choose a model that supports function tools with Chat Completions. The default `LLM_BASE_URL` is `https://api.openai.com/v1`. Live requests may incur charges.

```sh
uv run main.py
```

Try asking “Which files are here?” and then “Which of those are Python files?” Type `exit` or `quit` to end the conversation.

## Inspect a model call

Capture is off by default. Use `CAPTURE_LLM=1 uv run main.py` to save successful JSON exchanges under `output/<conversation-id>/`. Match `requests/001.json` with `responses/001-tool-call.json` or `responses/001-reply.json`. For responses only, use `CAPTURE_RESPONSES=1` instead.

Captures may contain private messages and tool results. Keep them local. See [examples](examples/) for sanitized responses.

## Acknowledgments

This project follows the learning path in [Learn Claude Code](https://github.com/shareAI-lab/learn-claude-code) by shareAI Lab ([MIT license](https://github.com/shareAI-lab/learn-claude-code/blob/main/LICENSE)). The examples here explore the agent loop using Python, HTTPX, and Chat Completions.
