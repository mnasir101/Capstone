# Capstone Final LangGraph

This is the final capstone version that uses LangGraph together with a Quran MCP server to create a Quran-grounded chat workflow.

## What this project adds beyond the earlier Capstone

- a real chat app
- LangGraph orchestration
- a retrieval step that queries the Quran MCP server
- a drafting step that writes a Quran-based answer
- an evaluator step that improves the draft answer
- ayah-number citations in the final answer

## Main files

- `quran_mcp_server.py` - local Quran MCP server for this final project
- `mcp_client.py` - Python MCP client wrapper used by the graph
- `langgraph_chat.py` - LangGraph chat app
- `run_quran_mcp_server.sh` - launcher for the local Quran MCP server
- `.env.example` - environment variables template
- `smoke_test_server.py` - basic verification for the Quran MCP server

## Main documents

- `STUDENT_START_HERE.md` - beginner setup guide
- `TEST_PLAN.md` - validation and test checklist
- `LANGGRAPH_CONVERSATION_REFERENCE.md` - saved context and design notes
- `LANGGRAPH_HANDOFF_PROMPT.md` - reusable prompt for future AI or collaborator handoff

## Requirements

- Python 3
- an OpenAI API key
- internet access

Install packages:

```bash
pip install -r requirements.txt
```

## Setup

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Then edit `.env` and add your `OPENAI_API_KEY`.

## Fastest way to run

If your virtual environment is active, the simplest startup is:

```bash
python langgraph_chat.py
```

`langgraph_chat.py` now auto-starts the local Quran MCP server if it is not already running.

You should also see visible progress messages while it works through:

- planning
- retrieval
- drafting
- review

## Run the Quran MCP server manually

Mac or Linux:

```bash
QURAN_MCP_PORT=8102 ./run_quran_mcp_server.sh
```

Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8102"
.\.venv\Scripts\python.exe .\quran_mcp_server.py
```

The local MCP URL is:

- `http://127.0.0.1:8102/mcp`

## Run the LangGraph chat app manually

In a second terminal:

Mac or Linux:

```bash
source .venv/bin/activate
python langgraph_chat.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python .\langgraph_chat.py
```

Use the manual two-terminal flow only if you want separate control over the server process.

## How the graph works

1. Planner node creates topic search queries.
2. Retrieval node calls the Quran MCP server.
3. Draft node writes a Quran-grounded answer.
4. Review node improves the draft answer.
5. The final improved answer is shown to the user.

## Current verified status

- `smoke_test_server.py` passes with `3/3 tests passed`
- the LangGraph chat app runs successfully with the local Quran MCP server
- the one-command startup path now works through `python langgraph_chat.py`
- verified prompts include:
  - `What does the Quran say about forgiveness?`
  - `what quran says for patience`
  - `how many times the name 'Muhammad' is mentioned in quran`
  - `what quran says about kids`

## Example questions

- `What does the Quran say about forgiveness?`
- `What does the Quran teach about patience?`
- `What does the Quran say about justice?`
- `What does the Quran say about kindness to parents?`

## Test the server layer

Mac or Linux:

```bash
./.venv/bin/python smoke_test_server.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe .\smoke_test_server.py
```

## Student note

If you want a simpler step-by-step guide, read:

- `STUDENT_START_HERE.md`

If you want saved context, validation guidance, or a future handoff prompt, also read:

- `TEST_PLAN.md`
- `LANGGRAPH_CONVERSATION_REFERENCE.md`
- `LANGGRAPH_HANDOFF_PROMPT.md`
