# Capstone Final SDK

This is the final capstone version that uses the OpenAI SDK together with a Quran MCP server to create a Quran-grounded chat environment.

## What this project adds beyond the earlier Capstone

- a real chat app
- OpenAI SDK integration
- Quran MCP tool usage during answering
- subject-based responses grounded in Quran evidence
- ayah-number citations in the answer
- a second review agent that improves the first answer

## Main files

- `quran_mcp_server.py` - local Quran MCP server for this final project
- `chat_sdk.py` - OpenAI SDK chat app
- `quran_mcp_client.py` - local Python MCP client used by the chat app
- `run_quran_mcp_server.sh` - launcher for the local Quran MCP server
- `.env.example` - environment variables template
- `smoke_test_server.py` - basic verification for the Quran MCP server

## Main documents

- `STUDENT_START_HERE.md` - beginner setup guide
- `TEST_PLAN.md` - validation and test checklist
- `SDK_CONVERSATION_REFERENCE.md` - saved session history and decisions
- `SDK_HANDOFF_PROMPT.md` - reusable prompt for future AI or collaborator handoff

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
cd "<YOUR_PROJECT_PATH>/capstone_final_sdk"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_sdk"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Then edit `.env` and add your `OPENAI_API_KEY`.

## Run the Quran MCP server

Mac or Linux:

```bash
QURAN_MCP_PORT=8101 ./run_quran_mcp_server.sh
```

Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8101"
.\.venv\Scripts\python.exe .\quran_mcp_server.py
```

The local MCP URL is:

- `http://127.0.0.1:8101/mcp`

## Run the chat app

In a second terminal:

Mac or Linux:

```bash
source .venv/bin/activate
python chat_sdk.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python .\chat_sdk.py
```

## How it works

1. The first agent receives the user question.
2. It uses the Quran MCP server tools to retrieve relevant Quran evidence.
3. It drafts a summary-based answer with ayah references.
4. A second review agent checks the answer and improves it.
5. The final improved answer is shown to the user.

## Example questions

- `What does the Quran say about mercy?`
- `What does the Quran teach about patience?`
- `What does the Quran say about gratitude?`
- `What does the Quran say about speaking kindly?`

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
- `SDK_CONVERSATION_REFERENCE.md`
- `SDK_HANDOFF_PROMPT.md`
