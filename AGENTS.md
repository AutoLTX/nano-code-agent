# nano-code-agent

We learn software engineering by building a coding agent from scratch that we will use ourselves.

## Language

Communicate with the user in Chinese, keeping English technical terms where useful. Use English for code, comments, docstrings, project documentation, and commit messages. Prefer English for system prompts. Follow the user's explicit preferences for the current task.

## How we work

- The user leads the design. For a new architectural decision, explain the problem, invite the user's ideas, and discuss trade-offs together. Proceed with settled decisions and routine details without repeatedly asking for confirmation.
- Build one small, runnable step at a time. Explain the inputs, outputs, and data flow, then check predictions against actual results. When the user asks how something works, answer first and leave room for hands-on practice. Avoid implementing future lessons ahead of time.
- Use `learn-claude-code` as a syllabus. Understand the problem, design and implement our own solution, then compare it with the tutorial and test the differences. Read the source together first if the user asks. Avoid copying the tutorial's code, directory layout, or technology choices.
- Evolve one project. Start with the simplest working implementation. Refactor when repetition, maintenance, or new requirements expose a concrete problem. Explain what each abstraction solves before introducing it.
- Keep learning resources, open questions, and experiment notes in the separate `AgenticLearningMaterials` repository. Keep project code and collaboration guidelines here.

## Session handoff

At the start of a session, check the repository files and Git status alongside the user's latest request. After each milestone, briefly update this section with verified results and the next step. Keep plans distinct from completed work.

- **Current state** — We have agreed on the development approach. We have yet to make the first model call.
- **Next step** — Choose one model provider and API protocol. Send a single HTTP request from Python without a provider SDK. Inspect the request, response body, and stop reason. Load credentials from environment variables and keep them out of source code, logs, and Git.
- **Later** — Add multi-turn history, tool calling, and the agent loop incrementally. Evaluate LiteLLM when multiple providers are needed. Defer a provider abstraction until then.
