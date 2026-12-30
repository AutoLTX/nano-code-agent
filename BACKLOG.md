# Backlog

Possible future work. Priorities and scope are open.

## Model support

- [ ] Add DeepSeek support. Check tool calls and message history in thinking mode.
- [ ] Support the OpenAI Responses API alongside Chat Completions.

## Architecture

- [ ] Separate model calls from the agent loop when provider differences start affecting the loop.
- [ ] Evaluate whether LiteLLM simplifies support for multiple providers.

## User experience

- [ ] Stream responses so users can read the output as it arrives.

## Security

- [ ] Keep passwords, API keys, and tokens out of agent tools, model context, and logs. Restrict file and shell access to credential files such as `.env`, pass only approved environment variables to subprocesses, and redact secrets in tool output and errors before logging or sending them to the model. Test these paths with fake credentials.
