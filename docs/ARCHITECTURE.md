# Architecture

The repository is organized as a learning path and a small Python package.

- **Models**: provider interface and OpenAI-compatible HTTP client.
- **Tools**: JSON-schema tool definitions, registry, argument parsing, and safe calculator.
- **Agent**: bounded observe/act loop with tool execution.
- **Planning**: explicit task plan and progress tracking.
- **Memory**: bounded in-process conversation history.
- **RAG**: lexical retrieval baseline to explain retrieval/context assembly.
- **Multi-agent**: sequential researcher → critic → writer demonstration.

## Design boundaries

This is an educational starter kit, not a production agent platform. Add authentication, authorization, audit logs, rate limits, robust tracing, persistent storage, prompt-injection defenses, and human approval before exposing tools to real users.
