# nano-code-agent

## Required practices

- Discuss in Chinese. Write code, comments, documentation, and commits in English unless the user requests otherwise.
- Let the user lead design decisions. Explain trade-offs before major changes. When asked for an explanation, answer before editing.
- Build one runnable step at a time. Explain the data flow, test the result, and introduce abstractions only for concrete needs. Use `learn-claude-code` as a syllabus and write independent implementations.
- Use uv for Python and dependencies (`uv sync --locked`, `uv add`, `uv remove`). Keep `.env` and `.venv/` out of Git.
- Never inspect `.env`, dump environment variables, or expose credentials. Mock configuration and HTTP in tests. Leave live API runs to the user.
- At session start, check Git status and read the relevant source. Treat the snapshot and backlog as revisable context. Revisit design choices as needs change.
- After code changes or edits to either file, review both `AGENTS.md` and [BACKLOG.md](BACKLOG.md). Update only affected entries. Remove completed or outdated tasks and refresh any related snapshot items.
- Keep the snapshot to three bullets at most. Replace stale details instead of appending history. Keep history in Git and study notes in `AgenticLearningMaterials`.

## Session snapshot

- The single-task loop works live. Its only tool currently runs `ls` and sends visible directory entries to the model.
- Chat Completions with function tools returned HTTP 400 for `gpt-6.3-astra` at default reasoning effort.
- Next discussion: [opt-in tracing](BACKLOG.md#observability). A tool result can also be a rejection.
