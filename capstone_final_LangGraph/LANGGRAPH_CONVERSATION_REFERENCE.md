# LangGraph Conversation Reference

## Purpose

This document saves the important background, design decisions, and current state for `capstone_final_LangGraph`.

It is intended for:

- resuming work later
- handing the project to another AI assistant
- understanding how it relates to the base capstone and SDK final version
- reviewing what has been scaffolded and what still needs validation

## Relationship to the other project versions

This project is one of three related Quran capstone versions:

- `Capstone` = Quran MCP foundation project
- `capstone_final_sdk` = final chat version using the OpenAI SDK
- `capstone_final_LangGraph` = final chat version using LangGraph orchestration

The intended learning order remains:

1. `Capstone`
2. `capstone_final_sdk`
3. `capstone_final_LangGraph`

## Session context

This LangGraph final project was created as a second final-capstone implementation so the original `Capstone` project would remain untouched.

The goal was to satisfy the final capstone requirements with a more explicit workflow than the SDK version:

- planner step
- retrieval step
- draft answer step
- review/improve step

## This session's practical work

During this session, the project was not only documented. It was also set up locally, executed, and debugged.

The work completed included:

- creating the local `.venv`
- installing dependencies
- creating `.env`
- configuring the OpenAI API key locally
- fixing the launcher script
- fixing the local MCP client wrapper
- running the server smoke test successfully
- running the LangGraph chat app with a real topic question

## Latest continuation saved

A later continuation session extended the project beyond the initial run-fix pass.

That follow-up work included:

- confirming the earlier execution state from saved project context
- verifying the smoke test still passes
- re-running the live LangGraph flow
- diagnosing a user-facing `httpx.ConnectError` that happened when the chat was launched without the local Quran MCP server running
- updating `langgraph_chat.py` so it can automatically start the local Quran MCP server when needed
- making the auto-start logic use the same Python interpreter as the chat process
- avoiding subprocess output buffering issues by sending spawned server output to `DEVNULL`
- adding visible progress output for the main graph stages so the app no longer feels frozen during slower requests

This means the current project state is more execution-ready than the earlier saved version.

## What this project is meant to do

`capstone_final_LangGraph` is a Quran-grounded chat workflow built with:

- LangGraph
- LangChain OpenAI
- a local Quran MCP server
- a local Python MCP client

The workflow should:

1. accept a topic-based user question
2. generate search queries
3. retrieve Quran evidence from the local Quran MCP server
4. draft a Quran-based answer
5. run a review step to improve the draft
6. return a final answer with ayah references

## Main code files

- `quran_mcp_server.py`
- `mcp_client.py`
- `langgraph_chat.py`
- `run_quran_mcp_server.sh`
- `smoke_test_server.py`

## What is already known from the scaffold

- The project has its own local Quran MCP server.
- The project has a LangGraph-based chat entry point.
- The graph currently has these nodes:
  - planner
  - retrieve
  - draft
  - review
- The MCP client is intended to talk to:
  - `http://127.0.0.1:8102/mcp`

## Safe fix applied during this session

The launcher script had the same environment-variable issue previously seen in the SDK version.

The original line used:

- `exec FASTMCP_PORT=...`

This was updated to:

- `exec env FASTMCP_PORT=...`

That makes the launcher command itself consistent with the intended shell behavior.

## Additional runtime fix applied during this session

The local MCP client wrapper in `mcp_client.py` was written against an older `mcp` package API.

The installed package behaved differently:

- `streamable_http_client()` returned 3 values, not 2
- tool results used compatibility differences such as:
  - `isError` instead of `is_error`
  - possible differences in structured content attribute naming

The wrapper was updated so it now works with the installed package version.

## Important architectural note

This project already follows the better local architecture compared with the original SDK scaffold:

- it uses a local Python MCP client in `mcp_client.py`
- it does not rely on OpenAI’s remote MCP `server_url` pattern against `localhost`

That is the right direction because a local `127.0.0.1` MCP URL is not reachable from OpenAI’s side when treated as a remote MCP server.

## Current design flow

The LangGraph workflow in `langgraph_chat.py` currently works like this:

1. `planner_node`
   - creates search queries from the user question
2. `retrieval_node`
   - calls `search_quran` through the local MCP client
3. `draft_node`
   - writes a first Quran-grounded answer
4. `review_node`
   - improves the answer for clarity and grounding

## Current startup behavior

`langgraph_chat.py` now has a more robust startup path.

When you run it:

1. it checks whether the local Quran MCP server is already listening on port `8102`
2. if the server is not running, it starts `quran_mcp_server.py` automatically
3. it waits for the server to become reachable
4. it runs the LangGraph chat loop
5. on normal exit, it cleans up the auto-started server process

Manual server startup is still supported, but it is no longer required for the normal happy path.

## Current runtime visibility

The chat app now prints progress messages during each question, including:

- planning search queries
- retrieval start
- each retrieval query number
- draft stage
- review stage

That makes it easier to understand whether the app is working or just waiting on network and model responses.

## Verified execution result

The project was executed with the question:

- `What does the Quran say about forgiveness?`

The LangGraph app completed successfully and returned a forgiveness-focused Quran-based answer.

That confirms the following path works:

1. planner node runs
2. retrieval node calls the local Quran MCP server
3. draft node produces an answer
4. review node produces the final answer

Additional interactive prompts were also answered successfully in a later continuation:

- `what quran says for patience`
- `how many times the name 'Muhammad' is mentioned in quran`
- `what quran says about kids`

## Current known status

- The project scaffold exists and the design is sound.
- The launcher script now uses:
  - `exec env FASTMCP_PORT=...`
- The runtime MCP client compatibility issue was fixed.
- The local Quran MCP server smoke test passed:
  - `3/3 tests passed`
- The LangGraph chat app was executed successfully with a real prompt.
- `langgraph_chat.py` can now auto-start the local Quran MCP server when needed.
- `langgraph_chat.py` now shows stage-by-stage progress while answering.
- the auto-start path uses the same Python interpreter that launched the chat app.
- The project is now runnable locally.

## Current limitations

This project now runs, but it has not yet received the same quality-improvement pass that was applied to `capstone_final_sdk`.

That means the following still remain likely improvement areas:

- stricter final answer formatting
- stronger retrieval fallback behavior for common topics
- tighter ayah-reference discipline
- reduction or mitigation of the Python 3.14 warning from LangChain/Pydantic compatibility layers

## Likely next improvements

Based on the SDK work, the LangGraph version will likely benefit from:

- MCP client compatibility updates if the installed `mcp` package differs from the scaffold assumptions
- stricter final-answer format enforcement
- explicit allowed-reference extraction from evidence
- fallback topic query generation for better retrieval quality
- an end-to-end manual test run with real prompts

## Recommended run order

### 1. Preferred execution path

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

That path now auto-starts the local Quran MCP server if it is not already running.

### 2. Optional manual server-first path

Use this if you want to inspect or manage the server separately.

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
source .venv/bin/activate
env FASTMCP_PORT=8102 python quran_mcp_server.py
```

Then, in another terminal:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
source .venv/bin/activate
python langgraph_chat.py
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
.\.venv\Scripts\Activate.ps1
$env:FASTMCP_PORT="8102"
python .\quran_mcp_server.py
```

## Best companion documents

- `README.md`
- `STUDENT_START_HERE.md`
- `TEST_PLAN.md`
- `LANGGRAPH_HANDOFF_PROMPT.md`

## Best next work item

The next high-value step for this project is a quality-improvement pass similar to the one completed for `capstone_final_sdk`, especially:

- enforcing `Summary`
- enforcing `Quran-based Answer`
- enforcing `Ayah References`
- improving retrieval quality for topic questions
