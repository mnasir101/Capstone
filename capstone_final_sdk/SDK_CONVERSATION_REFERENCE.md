# SDK Conversation Reference

## Purpose

This document saves the important work completed for `capstone_final_sdk` during the current session.

It is meant to help with:

- resuming work later
- explaining what was fixed and why
- reviewing the project without re-reading the whole chat
- handing the project to another AI assistant or collaborator

## Relationship to earlier capstone work

This SDK final project was built after the original base project:

- `Capstone` = Quran MCP foundation project
- `capstone_final_sdk` = final chat version using the OpenAI SDK

For the earlier base-project history, also see:

- `../Capstone/CAPSTONE_HANDOFF_PROMPT.md`
- `../../Week 5/Project 4/Project4_Output/capstone-conversation-reference.md`

## Session goals

The session focused on:

- practicing the original `Capstone` project first
- moving into `capstone_final_sdk`
- setting up the SDK project locally
- running the SDK project end to end
- debugging why the SDK chat app failed
- improving answer formatting and retrieval quality
- saving the outcomes in project documents

## Major outcomes

- The SDK project now has its own local `.venv`.
- Its dependencies were installed successfully.
- `.env` was created from `.env.example`.
- A valid `OPENAI_API_KEY` was configured locally.
- The SDK project Quran MCP server was started and smoke-tested.
- The SDK chat app was debugged and made to run successfully.
- The answer format was tightened to require:
  - `Summary`
  - `Quran-based Answer`
  - `Ayah References`
- Retrieval quality was improved for topic-based questions such as `mercy`.

## Problems found and fixed

### 1. Launcher script bug

The SDK server launcher script had an environment-variable bug:

- `run_quran_mcp_server.sh` used:
  - `exec FASTMCP_PORT=...`
- that caused:
  - `exec: FASTMCP_PORT=8101: not found`

The fix was to run the Python process through `env`:

- `exec env FASTMCP_PORT="$QURAN_MCP_PORT" ...`

### 2. OpenAI MCP integration design issue

The first version of `chat_sdk.py` attempted to use the OpenAI Responses API with an MCP tool configured like this:

- `server_url = http://127.0.0.1:8101/mcp`

That failed with an OpenAI `424 Failed Dependency` error because:

- the Responses API tries to fetch the tool list from the MCP `server_url`
- `127.0.0.1` is only reachable from the local laptop
- OpenAI cannot reach the local machine's `localhost` directly

### 3. Local MCP client compatibility issue

After moving to a local Python MCP client approach, the installed `mcp` package had API differences:

- `streamable_http_client()` returned 3 values, not 2
- `CallToolResult` used `isError`, not `is_error`

The local SDK wrapper was updated to support this package version.

### 4. Retrieval quality issue

After tightening answer formatting, the `mercy` question became too conservative and returned no useful Quran references.

The fix was to improve evidence gathering by:

- keeping model-generated search queries
- adding local fallback topic queries
- adding topic-specific synonyms
- stopping after enough ayah-backed evidence is collected

## Files changed during this session

- `chat_sdk.py`
- `quran_mcp_client.py`
- `run_quran_mcp_server.sh`
- `.env`

## Files added during this session

- `quran_mcp_client.py`
- `SDK_CONVERSATION_REFERENCE.md`
- `TEST_PLAN.md`
- `SDK_HANDOFF_PROMPT.md`

## Current working architecture

The SDK project now works like this:

1. User asks a topic question.
2. The app generates search queries.
3. The app talks to the local Quran MCP server using a local Python MCP client.
4. Quran evidence is collected locally.
5. OpenAI creates a first answer from that evidence.
6. A second OpenAI review step improves the answer.
7. The final answer is printed with ayah references.

## Current run order

### 1. Start the local Quran MCP server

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

### 2. In a second terminal, run the chat app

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

## Current known-good checks

The following were verified during the session:

- the local SDK server smoke test passed
- the SDK chat app launched successfully
- the question `What does the Quran say about mercy?` completed successfully
- the answer used the required structure:
  - `Summary`
  - `Quran-based Answer`
  - `Ayah References`

## Example verified topic output

The improved `mercy` test produced ayah references including:

- `31:3`
- `36:44`
- `3:132`
- `27:77`
- `44:6`

## Known limitations

- The chat app still depends on a live OpenAI API key.
- The Quran evidence quality depends on search quality, so some topics may still need better synonym handling.
- The local Quran MCP server must already be running before `chat_sdk.py` is started.

## Best next improvements

- expand fallback topic mappings beyond the current small synonym set
- add a dedicated automated test for `chat_sdk.py` prompt structure
- create a student-friendly practice worksheet for topic questions
- mirror the same stability improvements into `capstone_final_LangGraph`

## Best files to open next

- `README.md`
- `STUDENT_START_HERE.md`
- `TEST_PLAN.md`
- `SDK_HANDOFF_PROMPT.md`
- `chat_sdk.py`
