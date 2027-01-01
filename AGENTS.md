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

- **Verified** — The user ran the single-task Chat Completions loop locally and saw a directory listing followed by the assistant's answer. Offline tests also exercised the loop with mocked HTTP and real `/bin/ls`. The only registered tool, `run_bash`, accepts exactly `ls`. Visible entry names are sent to the model.
- **Compatibility** — The user's `gpt-6.3-astra` text request succeeded, but adding function tools with the default reasoning effort returned HTTP 400 on the first request. The successful retry followed a suggested `gpt-4.1-mini` override. The exact model used for that run was not logged.
- **Next discussion** — Review the Observability section of [BACKLOG.md](BACKLOG.md). Opt-in tracing is still pending. Start by distinguishing tool requests, actual executions, and returned results using the call ID. Keep sensitive data out of traces.
- **Local testing** — Mock HTTP and configuration in automated tests. Leave live requests to the user. Do not inspect `.env` or dump environment variables. Keep credentials out of logs and Git.
- **Later** — Consider multi-turn chat and review the safeguards in the backlog before expanding shell access.
