# SDK Test Plan

## Purpose

This test plan helps validate `capstone_final_sdk` as a working final-capstone project.

It covers:

- local setup validation
- Quran MCP server validation
- SDK chat workflow validation
- answer quality checks
- regression checks after future changes

## Project under test

- Project: `capstone_final_sdk`
- Main chat app: `chat_sdk.py`
- Local Quran MCP server: `quran_mcp_server.py`
- Local MCP server port: `8101` by default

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
cd "<YOUR_PROJECT_PATH>/capstone_final_sdk"
./.venv/bin/python smoke_test_server.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_sdk"
.\.venv\Scripts\python.exe .\smoke_test_server.py
```

Expected result:

- `3/3 tests passed`

## Manual run sequence

### Step 1. Start the local Quran MCP server

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_sdk"
source .venv/bin/activate
env FASTMCP_PORT=8101 python quran_mcp_server.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_sdk"
.\.venv\Scripts\Activate.ps1
$env:FASTMCP_PORT="8101"
python .\quran_mcp_server.py
```

Expected result:

- the server starts without traceback
- it listens on `http://127.0.0.1:8101/mcp`
- a plain browser-style check may return `406`, which is acceptable for this MCP endpoint

### Step 2. Start the chat app

In a second terminal:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_sdk"
source .venv/bin/activate
python chat_sdk.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_sdk"
.\.venv\Scripts\Activate.ps1
python .\chat_sdk.py
```

Expected result:

- the app prints:
  - `Quran Chat - OpenAI SDK Final`
- the app accepts a question at the `You:` prompt

## Functional test cases

### TC-01 Server smoke test

- Objective: verify the local Quran MCP server logic
- Input: `smoke_test_server.py`
- Expected:
  - `search_quran` passes
  - `get_ayah` passes
  - `show_surah` passes

### TC-02 Chat app startup

- Objective: verify the SDK chat app starts cleanly
- Input: run `python chat_sdk.py`
- Expected:
  - no import error
  - no OpenAI auth error if key is valid
  - app waits for a question

### TC-03 Topic answer: mercy

- Prompt:
  - `What does the Quran say about mercy?`
- Expected:
  - answer is returned without crashing
  - answer includes:
    - `Summary`
    - `Quran-based Answer`
    - `Ayah References`
  - at least 2 ayah references appear
  - references come from the retrieved evidence, not invented citations

### TC-04 Topic answer: patience

- Prompt:
  - `What does the Quran say about patience?`
- Expected:
  - structured answer
  - evidence-based explanation
  - ayah references listed clearly

### TC-05 Topic answer: gratitude

- Prompt:
  - `What does the Quran say about gratitude?`
- Expected:
  - structured answer
  - ayah references listed clearly
  - response remains beginner-friendly

### TC-06 Topic answer with limited evidence

- Prompt:
  - ask a more unusual topic, for example:
    - `What does the Quran say about modern social media?`
- Expected:
  - app should not invent evidence
  - it should clearly state limits if evidence is not direct

### TC-07 Multi-turn continuity

- Prompt sequence:
  - `What does the Quran say about mercy?`
  - `Can you explain that more simply?`
- Expected:
  - the app continues the conversation
  - the follow-up remains grounded and readable

## Answer quality checklist

For each topic answer, check:

- the answer has all 3 sections
- the summary is short and readable
- the explanation uses simple language
- the answer does not overclaim beyond evidence
- the ayah references are explicit
- the answer sounds like a study assistant, not a generic chatbot

## Regression checklist after code changes

After future edits, rerun:

- `smoke_test_server.py`
- one `mercy` topic test
- one `patience` topic test
- one “limited evidence” topic test

## Common failure cases

### Missing API key

Symptom:

- app exits with missing `OPENAI_API_KEY`

Fix:

- update `.env`

### Quran MCP server not running

Symptom:

- chat app fails to retrieve local Quran evidence

Fix:

- start `quran_mcp_server.py` first

### Port conflict

Symptom:

- bind error on `8101`

Fix:

- choose another free port
- update `.env` and startup command to match

### Weak retrieval

Symptom:

- answer says little evidence was found for a common topic

Fix:

- improve fallback topic mappings or search query generation

## Pass criteria

The project passes this test plan when:

- smoke test passes
- chat app launches
- common topic prompts return structured answers
- `Ayah References` are included explicitly
- no critical crashes happen during normal topic questions
