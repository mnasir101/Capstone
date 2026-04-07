# LangGraph Handoff Prompt

Use the prompt below when you want another AI assistant, future Cursor chat, or collaborator to understand `capstone_final_LangGraph` quickly and continue safely.

## Reusable prompt

```text
You are helping with my `capstone_final_LangGraph` project.

Project path:
<YOUR_PROJECT_PATH>/capstone_final_LangGraph

Please read and use these files first:
- README.md
- STUDENT_START_HERE.md
- TEST_PLAN.md
- LANGGRAPH_CONVERSATION_REFERENCE.md
- langgraph_chat.py
- mcp_client.py
- quran_mcp_server.py
- run_quran_mcp_server.sh
- smoke_test_server.py

Project summary:
- This is the final capstone version built with LangGraph.
- It uses a local Quran MCP server plus a LangGraph workflow.
- The workflow is intended to include:
  - planner
  - retrieval
  - draft answer
  - review/improve
- The project should answer topic-based questions using Quran evidence and include ayah references.

Current local defaults:
- Quran MCP URL:
  http://127.0.0.1:8102/mcp
- Quran MCP port:
  8102
- local environment file:
  .env
- local virtual environment:
  .venv

Dependencies:
- langgraph
- langchain-openai
- mcp
- httpx
- python-dotenv

Important architecture:
- This project uses a local Python MCP client in `mcp_client.py`.
- That is the correct approach for a localhost MCP server.
- Avoid redesigning this into an OpenAI remote MCP `server_url` call against `127.0.0.1`, because a local URL is not reachable from OpenAI’s side.

Current intended run order:
1. Open a terminal in `capstone_final_LangGraph`.
2. Activate `.venv`.
3. Run:
   python langgraph_chat.py
4. By default, let `langgraph_chat.py` auto-start the local Quran MCP server if it is not already running.
5. Only use a separate server terminal when you explicitly want manual control over the server process.

Optional manual server-first run:
- Mac/Linux:
  env FASTMCP_PORT=8102 python quran_mcp_server.py
- Windows PowerShell:
  $env:FASTMCP_PORT="8102"
  python .\quran_mcp_server.py

Current graph design:
1. planner node builds search queries
2. retrieval node gets Quran evidence from the local MCP server
3. draft node writes a Quran-based answer
4. review node improves the draft

Current known status:
- The project scaffold exists and the design is sound.
- The launcher script was updated to use:
  - `exec env FASTMCP_PORT=...`
- The local MCP client compatibility issue was fixed for the currently installed `mcp` package.
- The local Quran MCP server smoke test passed.
- The LangGraph chat app was executed successfully with a real prompt:
  - `What does the Quran say about forgiveness?`
- Later continuation work also validated prompts such as:
  - `what quran says for patience`
  - `how many times the name 'Muhammad' is mentioned in quran`
  - `what quran says about kids`
- `langgraph_chat.py` now auto-starts the local Quran MCP server if it is not already running.
- `langgraph_chat.py` prints visible progress for planner, retrieval, draft, and review stages.
- The auto-start path uses the same Python interpreter as the active chat process.
- The project is now runnable locally.

What to check before changing anything:
- whether the auto-start behavior still works cleanly
- whether stage progress messages still match the real execution flow
- whether the final answer format is strict enough
- whether common topic retrieval is strong enough
- whether startup works end to end without crashes

Testing expectations:
- Run:
  ./.venv/bin/python smoke_test_server.py
- Then manually test prompts such as:
  - What does the Quran say about forgiveness?
  - What does the Quran teach about patience?
  - What does the Quran say about justice?
- Also confirm the one-command startup path:
  - `python langgraph_chat.py`
- If auto-start is being tested, make sure no other process is already listening on `8102`

What to protect:
- Keep the local MCP client approach.
- Keep the planner -> retrieve -> draft -> review graph structure unless there is a strong reason to change it.
- Keep answers grounded in retrieved Quran evidence.
- Keep explicit ayah references in the final answer.

Documentation expectations:
- If behavior changes, update:
  - README.md
  - STUDENT_START_HERE.md
  - TEST_PLAN.md
  - LANGGRAPH_CONVERSATION_REFERENCE.md
  - LANGGRAPH_HANDOFF_PROMPT.md

If this project is moved to another laptop:
- replace `<YOUR_PROJECT_PATH>` with the real path
- recreate `.venv`
- set a valid `OPENAI_API_KEY` in `.env`
- change the port if `8102` is not available
- update `QURAN_MCP_URL` in `.env` if the port changes

Before making a new enhancement:
1. summarize the current graph architecture
2. identify whether the change affects planner, retrieval, draft, review, or docs
3. prefer the smallest safe change
4. rerun smoke_test_server.py
5. retest at least one real topic question
6. update docs if behavior changed
```

## When to use this prompt

Use this prompt when:

- starting a new Cursor chat for the LangGraph final project
- handing the project to another assistant
- returning later and wanting fast context
- asking for enhancements while preserving the current architecture

## Notes

- Pair this prompt with `LANGGRAPH_CONVERSATION_REFERENCE.md` for project context.
- Pair this prompt with `TEST_PLAN.md` for validation.
- Pair this prompt with `STUDENT_START_HERE.md` for beginner setup.
