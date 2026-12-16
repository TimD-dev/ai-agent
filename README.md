# AI Agent

A small CLI AI agent built in Python. It uses an LLM (via OpenRouter) to answer prompts and can call tools to inspect, read, write, and run files inside a workspace (`./calculator`).

## Features

- Chat with an LLM from the command line
- Tool calling with function execution loop
- Built-in tools:
  - `get_files_info` – list files and directories
  - `get_file_content` – read file contents
  - `write_file` – write or overwrite files
  - `run_python_file` – run Python files in the workspace
- Verbose mode for token usage, model info, and tool calls

## Setup

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Create a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

```bash
uv run main.py "Your prompt here"
```

Show token usage, model name, and tool call details:

```bash
uv run main.py "Your prompt here" --verbose
```

## Project Structure

- `main.py` – CLI entry point and agent loop
- `prompts.py` – system prompt
- `call_functions.py` – tool schemas and dispatch
- `functions/` – tool implementations
- `config.py` – workspace and iteration settings
- `calculator/` – sample workspace for the agent
- `test_*.py` – unit tests for the tools

## Tests

```bash
uv run pytest
```
