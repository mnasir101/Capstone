# SDK Handoff Prompt

Use the prompt below when you want another AI assistant, future Cursor chat, or collaborator to understand `capstone_final_sdk` quickly and continue safely.

## Reusable prompt

```text
You are helping with my `capstone_final_sdk` project.

Project path:
<YOUR_PROJECT_PATH>/capstone_final_sdk

Please read and use these files first:
- README.md
- STUDENT_START_HERE.md
- TEST_PLAN.md
- SDK_CONVERSATION_REFERENCE.md
- chat_sdk.py
- quran_mcp_server.py
- run_quran_mcp_server.sh
- smoke_test_server.py

Project summary:
- This is the final capstone version built with the OpenAI SDK.
- It uses a local Quran MCP server plus an OpenAI chat app.
- The local Quran MCP server provides Quran search and lookup tools.
- The chat app answers topic-based questions using Quran evidence.
- A second review step improves the first drafted answer.

Current local defaults:
- Quran MCP URL:
  http://127.0.0.1:8101/mcp
- Quran MCP port:
  8101
- local environment file:
  .env
- local virtual environment:
  .venv

Dependencies:
- openai
- mcp
- httpx
- python-dotenv

Important architecture decision:
- Do NOT use the OpenAI Responses API remote MCP `server_url` pattern with `http://127.0.0.1:8101/mcp`.
- That failed because OpenAI cannot reach the local machine's `localhost`.
- Instead, this project now uses a local Python MCP client:
  - `quran_mcp_client.py`
- The local app gathers Quran evidence first, then passes that evidence into OpenAI draft and review steps.

Current run order:
1. Open a terminal in `capstone_final_sdk`.
2. Activate `.venv`.
3. Start the local Quran server:
   - Mac/Linux:
     env FASTMCP_PORT=8101 python quran_mcp_server.py
   - Windows PowerShell:
     $env:FASTMCP_PORT="8101"
     python .\quran_mcp_server.py
4. In a second terminal, activate `.venv`.
5. Run:
   python chat_sdk.py

Current chat flow:
1. user asks a topic question
2. app builds search queries
3. app retrieves Quran evidence through the local MCP client
4. OpenAI drafts an answer
5. OpenAI review step improves the draft
6. final answer is shown

Current output expectations:
- Every final answer should use exactly these sections:
  - Summary
  - Quran-based Answer
  - Ayah References
- Ayah References should list explicit references like 31:3 or 36:44.
- The answer should cite only references present in the gathered evidence.

Current retrieval behavior:
- The app uses model-generated search queries first.
- It also adds local fallback topic mappings and synonym queries.
- Retrieval currently performs better for common topics such as:
  - mercy
  - patience
  - gratitude

Known fixes already applied:
- `run_quran_mcp_server.sh` was fixed to launch with `env FASTMCP_PORT=...`
- `chat_sdk.py` was changed away from the remote MCP Responses API pattern
- `quran_mcp_client.py` was added to talk to the local MCP server
- answer formatting was tightened to enforce the required section headings
- retrieval was improved with fallback queries and topic synonyms

What to protect:
- Keep the local MCP client approach unless there is a real remote MCP server URL available.
- Keep the strict output section headings.
- Keep the second review step.
- Keep the answer grounded in retrieved evidence only.

Testing expectations:
- Run:
  ./.venv/bin/python smoke_test_server.py
- Then manually test topic prompts such as:
  - What does the Quran say about mercy?
  - What does the Quran say about patience?
  - What does the Quran say about gratitude?

Documentation expectations:
- If behavior changes, update:
  - README.md
  - STUDENT_START_HERE.md
  - TEST_PLAN.md
  - SDK_CONVERSATION_REFERENCE.md

If this project is moved to another laptop:
- replace `<YOUR_PROJECT_PATH>` with the actual path
- recreate `.venv`
- set a valid `OPENAI_API_KEY` in `.env`
- change the port if `8101` is not available
- update `QURAN_MCP_URL` in `.env` if the port changes

Before making a new enhancement:
1. summarize the current working architecture
2. identify whether the change affects retrieval, drafting, review, or docs
3. prefer the smallest safe fix
4. retest smoke_test_server.py
5. retest at least one real topic question
6. update documentation if behavior changed
```

## When to use this prompt

Use this prompt when:

- starting a new Cursor chat for the SDK final project
- handing this SDK project to another assistant
- returning later and wanting fast context
- asking for enhancements without losing the current working behavior

## Notes

- Pair this prompt with `SDK_CONVERSATION_REFERENCE.md` for context.
- Pair this prompt with `TEST_PLAN.md` for validation.
- Pair this prompt with `STUDENT_START_HERE.md` for beginner setup.
