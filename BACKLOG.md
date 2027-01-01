# Backlog

Track project work here. Keep standalone learning questions in AgenticLearningMaterials.

## Features

- [ ] Add `read_file` and `write_file` one at a time, with access limited to the workspace.
- [ ] Evaluate a Session abstraction and persistent storage when users need to resume conversations across runs.
- [ ] Stream responses so users can read the output as it arrives.

## Model and API integrations

- [ ] Add DeepSeek support. Check tool calls and message history in thinking mode.
- [ ] Evaluate the Responses API for reasoning across tool calls. We started with Chat Completions to learn explicit message management and simplify provider comparisons.

## Architecture and maintainability

- [ ] Generate tool schemas from function signatures, type hints, and docstrings to avoid maintaining parameter definitions twice.
- [ ] Explore decorator-based registration to keep tool names, schemas, and handlers in sync.
- [ ] Isolate provider-specific response parsing if differences start complicating the agent loop.
- [ ] Evaluate whether LiteLLM simplifies support for multiple providers.

## Security and permissions

- [ ] Keep passwords, API keys, and tokens out of agent tools, model context, and logs. Restrict file and shell access to credential files such as `.env`, pass only approved environment variables to subprocesses, and redact secrets in tool output and errors before logging or sending them to the model. Test these paths with fake credentials.
- [ ] Decide when to ask for command approval and how to isolate the shell from private files and credentials.

## Reliability

- [ ] Evaluate Pydantic for validating model-generated arguments before invoking a tool.
- [ ] Handle timeouts, interactive commands, nonzero exit codes, and oversized output. Evaluate a 30-second timeout and a 10,000-character output limit.
- [ ] Detect repeated calls and test a 10-step loop limit. Report why the agent stopped.

## Observability

- [ ] Add an opt-in trace that distinguishes a requested tool call from a local execution and a result sent back to the model. Link these events by call ID and record the tool name, status, and duration. Verify that rejected commands never appear as executed.
- [ ] Show the request number, finish reason, latency, and token usage for each model call, plus totals per task. Omit credentials, raw arguments, prompts, and tool output from traces by default.
