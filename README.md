# Autonomous LLM Multi-Agent System

This project is a simple, autonomous multi-agent system designed to generate, plan, build, execute, and report on basic Python-based research ideas. It operates using a local Large Language Model (Ollama's `llama3`) to power various specialized agents.

## Project Structure

The project is organized into distinct modules, each handling a specific part of the autonomous pipeline:

```text
project/
├── main.py              # Main execution script that orchestrates the agent pipeline
├── agents/
│   ├── ideator.py       # Generates simple Python-based research ideas
│   ├── planner.py       # Converts ideas into actionable 3-5 step execution plans
│   ├── builder.py       # Writes standard Python code based on the execution plan
│   └── reporter.py      # Summarizes the results of the execution
├── tools/
│   ├── executor.py      # Safely executes the generated code and captures outputs/errors
│   └── llm.py           # Handles communication with the local Ollama instance
└── memory/
    └── storage.py       # Placeholder for future memory storage capabilities
```

## How It Works

The system follows a sequential 5-step workflow orchestrated by `main.py`:

1. **Ideation (`agents/ideator.py`)**: The system asks the LLM to generate a simple research idea. Constraints are applied to ensure the idea only requires standard Python libraries (e.g., text processing, logic puzzles, simple simulations).
2. **Planning (`agents/planner.py`)**: The generated idea is passed to the Planner, which breaks it down into a concise, 3-5 step execution plan.
3. **Code Generation (`agents/builder.py`)**: The Builder agent takes the plan and generates raw Python code to execute it. It is strictly instructed to avoid heavy external ML libraries and use standard built-in functions.
4. **Execution (`tools/executor.py`)**: The generated code is cleaned (removing markdown blocks) and executed locally within an isolated `exec()` environment. Output or any resulting errors are captured.
5. **Reporting (`agents/reporter.py`)**: The Reporter agent analyzes the original plan alongside the execution results (or errors) and drafts a short summary report.

## Prerequisites

To run this project, you need:

1. **Python 3.x**: Ensure Python is installed on your system.
2. **Requests Library**: The `tools/llm.py` script relies on the `requests` library to communicate with the local LLM.
   ```bash
   pip install requests
   ```
3. **Ollama**: A local instance of Ollama running the `llama3` model.
   - Install Ollama from [ollama.com](https://ollama.com/)
   - Pull and run the model:
     ```bash
     ollama run llama3
     ```

## Getting Started

1. Ensure your local Ollama server is running and accessible at `http://localhost:11434`.
2. Navigate to the project directory:
   ```bash
   cd /home/awais/Desktop/project
   ```
3. Run the main pipeline:
   ```bash
   python3 main.py
   ```

## Architecture Details

- **LLM Interface**: All interactions with the LLM are routed through `tools/llm.py`, which sends POST requests to `http://localhost:11434/api/generate`.
- **Safe Execution**: The `executor.py` script runs the dynamically generated code using Python's built-in `exec()` function, passing an isolated namespace to prevent polluting global variables.

## Future Enhancements
- Implement persistent memory in `memory/storage.py` to allow agents to learn from past runs.
- Add multi-turn conversations for agents to debug their own code iteratively if execution fails.
