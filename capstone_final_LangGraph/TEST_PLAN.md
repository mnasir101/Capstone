# LangGraph Test Plan

## Purpose

This test plan helps validate `capstone_final_LangGraph` as a working final-capstone project.

It covers:

- local setup validation
- local Quran MCP server validation
- LangGraph workflow validation
- answer quality checks
- regression checks after future changes

## Project under test

- Project: `capstone_final_LangGraph`
- Main chat app: `langgraph_chat.py`
- Local Quran MCP server: `quran_mcp_server.py`
- Local MCP client: `mcp_client.py`
- Default local MCP port: `8102`

## Preconditions

Before running these tests, confirm:

- `.venv` exists
- dependencies are installed from `requirements.txt`
- `.env` exists
- `OPENAI_API_KEY` is set
- the machine has internet access

## Quick smoke validation

Run this first:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
./.venv/bin/python smoke_test_server.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
.\.venv\Scripts\python.exe .\smoke_test_server.py
```

Expected result:

- `3/3 tests passed`

## Manual run sequence

### Step 1. Preferred one-command startup

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
source .venv/bin/activate
python langgraph_chat.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
.\.venv\Scripts\Activate.ps1
python .\langgraph_chat.py
```

Expected result:

- the app starts without traceback
- if the local Quran MCP server is not already running, it starts automatically
- the app prints stage progress while working
- the app accepts a question at the `You:` prompt

### Step 2. Optional manual server-first startup

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
source .venv/bin/activate
env FASTMCP_PORT=8102 python quran_mcp_server.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
.\.venv\Scripts\Activate.ps1
$env:FASTMCP_PORT="8102"
python .\quran_mcp_server.py
```

Expected result:

- the server starts without traceback
- it listens on `http://127.0.0.1:8102/mcp`
- a plain browser-style GET may return `406`, which is acceptable for this MCP endpoint

### Step 3. Start the LangGraph chat app

In a second terminal:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
source .venv/bin/activate
python langgraph_chat.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
.\.venv\Scripts\Activate.ps1
python .\langgraph_chat.py
```

Expected result:

- the app prints:
  - `Quran Chat - LangGraph Final`
- the app accepts a question at the `You:` prompt
- the app may also print auto-start and progress messages depending on whether the server was already running

## Functional test cases

### TC-01 Server smoke test

- Objective: verify the local Quran MCP server logic
- Input: `smoke_test_server.py`
- Expected:
  - `search_quran` passes
  - `get_ayah` passes
  - `show_surah` passes

### TC-02 LangGraph app startup

- Objective: verify the graph app starts cleanly
- Input: run `python langgraph_chat.py`
- Expected:
  - no import error
  - no OpenAI auth error if key is valid
  - auto-start works when the server is not already running
  - app waits for a question

### TC-03 Topic answer: forgiveness

- Prompt:
  - `What does the Quran say about forgiveness?`
- Expected:
  - answer is returned without crashing
  - answer includes an understandable summary
  - answer includes explicit ayah references
  - answer appears grounded in retrieved Quran evidence

### TC-04 Topic answer: patience

- Prompt:
  - `What does the Quran teach about patience?`
- Expected:
  - structured answer
  - evidence-based explanation
  - ayah references listed clearly

### TC-05 Topic answer: justice

- Prompt:
  - `What does the Quran say about justice?`
- Expected:
  - graph completes successfully
  - final answer remains beginner-friendly
  - ayah references are present

### TC-06 Limited-evidence behavior

- Prompt:
  - `What does the Quran say about modern artificial intelligence?`
- Expected:
  - the app should not invent direct Quran evidence
  - if evidence is limited, it should say so clearly

### TC-07 Graph flow sanity check

- Objective: verify the graph uses all planned stages
- Check:
  - planner generates search queries
  - retrieval gathers Quran evidence
  - draft node writes first answer
  - review node improves the draft

## Answer quality checklist

For each topic answer, check:

- the answer is understandable to a beginner
- the answer appears grounded in retrieved evidence
- ayah references are explicit
- the answer does not overclaim beyond the evidence
- the review step improves readability

## Regression checklist after code changes

After future edits, rerun:

- `smoke_test_server.py`
- one one-command startup test for `python langgraph_chat.py`
- one common topic prompt
- one limited-evidence prompt
- one startup test for `langgraph_chat.py`

## Common failure cases

### Missing API key

Symptom:

- app exits with missing `OPENAI_API_KEY`

Fix:

- update `.env`

### Local Quran MCP server not running

Symptom:

- LangGraph app fails during retrieval

Fix:

- use `python langgraph_chat.py` so it can auto-start the server
- or start `quran_mcp_server.py` manually first

### Port conflict

Symptom:

- bind error on `8102`

Fix:

- choose another free port
- update `.env` and startup command to match

### MCP client compatibility issue

Symptom:

- local MCP client crashes with attribute or unpacking errors

Fix:

- update `mcp_client.py` to match the installed `mcp` package API

### Weak retrieval quality

Symptom:

- common topic questions return weak or thin evidence

Fix:

- improve planner prompts or add fallback topic mappings

## Pass criteria

The project passes this test plan when:

- smoke test passes
- LangGraph app launches
- common topic prompts return useful answers
- ayah references are present
- no critical crashes happen during normal use
