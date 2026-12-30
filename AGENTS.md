# nano-code-agent

We learn software engineering by building a coding agent from scratch that we will use ourselves.

## Language

Communicate with the user in Chinese, keeping English technical terms where useful. Use English for code, comments, docstrings, project documentation, and commit messages. Prefer English for system prompts. Follow the user's explicit preferences for the current task.

## How we work

- The user leads the design. For a new architectural decision, explain the problem, invite the user's ideas, and discuss trade-offs together. Proceed with settled decisions and routine details without repeatedly asking for confirmation.
- Build one small, runnable step at a time. Explain the inputs, outputs, and data flow, then check predictions against actual results. When the user asks how something works, answer first and leave room for hands-on practice. Avoid implementing future lessons ahead of time.
- Use `learn-claude-code` as a syllabus. Understand the problem, design and implement our own solution, then compare it with the tutorial and test the differences. Read the source together first if the user asks. Avoid copying the tutorial's code, directory layout, or technology choices.
- Evolve one project. Start with the simplest working implementation. Refactor when repetition, maintenance, or new requirements expose a concrete problem. Explain what each abstraction solves before introducing it.
- Keep learning resources, general questions, and detailed study notes in the separate `AgenticLearningMaterials` repository. Track possible future work in [BACKLOG.md](BACKLOG.md).

## Development environment

Use uv for Python and dependency management. Run `uv sync --locked` to reproduce the environment, `uv run main.py` to start, and `uv add` or `uv remove` to change dependencies. Keep `pyproject.toml`, `uv.lock`, and `.python-version` in Git. Keep `.venv/` and `.env` local.

## Session handoff

At the start of a session, check the repository files and Git status alongside the user's latest request. After each milestone, briefly update this section with verified results and the next step. Keep plans distinct from completed work.

- **Current state** — The Python 3.12 uv environment and the HTTP example passed a mocked request test. The user ran a live Chat Completions request. The response is saved in `examples/chat_completion_response.json`.
- **Next step** — Use the saved response to practice extracting the assistant message and finish reason offline. Load credentials from environment variables and keep them out of source code, logs, and Git.
- **Later** — Add multi-turn history, tool calling, and the agent loop incrementally. Evaluate LiteLLM when multiple providers are needed. Defer a provider abstraction until then.
