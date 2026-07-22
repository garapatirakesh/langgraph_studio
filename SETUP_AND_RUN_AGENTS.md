# LangGraph Example: Setup and Run Any Agent

This document explains how to set up the project from scratch and execute any of the example LangGraph agents in this repository.

## 1. Prerequisites

- Windows PC
- Python 3.11 installed
- Git installed (optional, if you cloned the repo)
- OpenAI API key

## 2. Project structure

This workspace contains these agent files:

- `my_agent/agent.py` — a simple tool-loop agent
- `my_agent/reflexion_agent.py` — reflexion-style agent
- `my_agent/reflection_agent_example.py` — reflection-style agent example
- `my_agent/react_agent_example.py` — ReAct-style agent example

It also includes config files for running each agent separately:

- `langgraph.agent.json`
- `langgraph.reflexion.json`
- `langgraph.reflection.json`
- `langgraph.react.json`

## 3. Create and activate a virtual environment

Open PowerShell in the repo root:

```powershell
cd C:\Users\Rakesh\vscode_projects\langgraph-example
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you already have a virtual environment, just activate it.

## 4. Install dependencies

Install the package dependencies for the project.

```powershell
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\pip install -r my_agent\requirements.txt
```

If you are using the `pyproject.toml` version instead, install via your package manager or editable install.

## 5. Create your `.env` file

Create a `.env` file at the repo root containing your OpenAI key:

```text
OPENAI_API_KEY=sk-...
```

This file is used by the agents so they can authenticate with the OpenAI API.

## 6. Use the correct config file for each agent

### Run `agent.py`

This agent uses the compiled graph object `graph`.

```powershell
uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.agent.json"
```

### Run `reflexion_agent.py`

This agent uses the compiled graph object `REFLEXION_AGENT`.

```powershell
uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.reflexion.json"
```

### Run `reflection_agent_example.py`

This agent uses the compiled graph object `REFLECTION_AGENT`.

```powershell
uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.reflection.json"
```

### Run `react_agent_example.py`

This agent uses the compiled graph object `REACT_AGENT`.

```powershell
uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.react.json"
```

## 7. What each config file contains

Each `langgraph.*.json` file points to one agent graph entrypoint.

- `langgraph.agent.json`: `./my_agent/agent.py:graph`
- `langgraph.reflexion.json`: `./my_agent/reflexion_agent.py:REFLEXION_AGENT`
- `langgraph.reflection.json`: `./my_agent/reflection_agent_example.py:REFLECTION_AGENT`
- `langgraph.react.json`: `./my_agent/react_agent_example.py:REACT_AGENT`

## 8. How to choose which agent to run

- Run `langgraph.agent.json` for the basic tool-loop agent.
- Run `langgraph.reflexion.json` for the reflexion loop agent.
- Run `langgraph.reflection.json` for the reflection review-and-revise agent.
- Run `langgraph.react.json` for the ReAct tool-and-think agent.

## 9. Fast verification

After starting the selected agent, watch the terminal or dev server output. If the config loads successfully, you will see the LangGraph runtime begin and the agent graph ready to accept requests.

## 10. Troubleshooting

### Invalid JSON errors

If you see a JSON parse error, verify the config file is valid JSON and does not contain comments or trailing commas.

### Missing API key

If `OPENAI_API_KEY` is not found, create the `.env` file at the repo root, or set it in PowerShell:

```powershell
$env:OPENAI_API_KEY = "sk-..."
```

### Use the virtual environment

Always run the `uvx` command from the activated `.venv` environment so the correct Python and dependencies are used.

## 11. Extra notes

- If your agent file is changed, restart the `langgraph dev` command.
- If you want to compare the agent styles visually, open `my_agent/agent_comparison.html` and `my_agent/reflection_vs_reflexion.html`.

---

That is the complete setup and execution guide for this LangGraph example project.
