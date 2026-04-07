# Project Index

This file is the main entry point for all Quran capstone project versions and their supporting documents.

## Projects Included

There are 3 related project versions:

1. `Capstone`
2. `capstone_final_sdk`
3. `capstone_final_LangGraph`

## What each project is

### 1. `Capstone`

This is the foundation project.

It includes:

- the local Quran MCP server
- Quran retrieval tools
- surah lookup by number and name
- multilingual surah output
- surah listing and search
- testing and strong beginner documentation

Start here if you want to understand the base project first.

### 2. `capstone_final_sdk`

This is the final capstone version built with the OpenAI SDK.

It includes:

- a subject-based chat app
- Quran-grounded answering
- ayah citations
- a second review/improver agent

Start here after understanding the base `Capstone` project if you want the simpler final solution.

### 3. `capstone_final_LangGraph`

This is the final capstone version built with LangGraph.

It includes:

- a graph-based agent workflow
- planner, retrieval, draft, and review steps
- Quran-grounded answering
- ayah citations
- a second review/improver step

Start here after the SDK version if you want the more structured orchestration version.

## Best reading order

If you are new to the work, use this order:

1. `Capstone/STUDENT_START_HERE.md`
2. `Capstone/README.md`
3. `FINAL_PROJECT_COMPARISON.md`
4. `capstone_final_sdk/README.md`
5. `capstone_final_LangGraph/README.md`

## Main documents by project

## Base project: `Capstone`

Best beginner documents:

- `Capstone/STUDENT_START_HERE.md`
- `Capstone/BEGINNER_GUIDE.md`
- `Capstone/NEW_LAPTOP_SETUP_CHECKLIST.md`

Main technical/project documents:

- `Capstone/README.md`
- `Capstone/TEST_PLAN.md`
- `Capstone/CAPSTONE_HANDOFF_PROMPT.md`

Main code files:

- `Capstone/server.py`
- `Capstone/run_capstone.sh`
- `Capstone/smoke_test_capstone.py`

History/reference documents:

- `Week 5/Project 4/Project4_Output/previous-session-review-notes.md`
- `Week 5/Project 4/Project4_Output/previous-session-chronological-log.md`
- `Week 5/Project 4/Project4_Output/capstone-conversation-reference.md`

## Final SDK project: `capstone_final_sdk`

Main documents:

- `capstone_final_sdk/README.md`
- `capstone_final_sdk/STUDENT_START_HERE.md`
- `capstone_final_sdk/.env.example`

Main code files:

- `capstone_final_sdk/quran_mcp_server.py`
- `capstone_final_sdk/chat_sdk.py`
- `capstone_final_sdk/run_quran_mcp_server.sh`
- `capstone_final_sdk/smoke_test_server.py`

## Final LangGraph project: `capstone_final_LangGraph`

Main documents:

- `capstone_final_LangGraph/README.md`
- `capstone_final_LangGraph/STUDENT_START_HERE.md`
- `capstone_final_LangGraph/.env.example`

Main code files:

- `capstone_final_LangGraph/quran_mcp_server.py`
- `capstone_final_LangGraph/mcp_client.py`
- `capstone_final_LangGraph/langgraph_chat.py`
- `capstone_final_LangGraph/run_quran_mcp_server.sh`
- `capstone_final_LangGraph/smoke_test_server.py`

## Comparison document

To compare the 2 final versions, read:

- `FINAL_PROJECT_COMPARISON.md`

## Which file to open depending on your goal

If your goal is:

- understand the whole project quickly:
  - `PROJECT_INDEX.md`
- start as a beginner:
  - `Capstone/STUDENT_START_HERE.md`
- move the project to another laptop:
  - `Capstone/NEW_LAPTOP_SETUP_CHECKLIST.md`
- understand the original working MCP version:
  - `Capstone/README.md`
- understand the final SDK version:
  - `capstone_final_sdk/README.md`
- understand the final LangGraph version:
  - `capstone_final_LangGraph/README.md`
- compare the final approaches:
  - `FINAL_PROJECT_COMPARISON.md`
- review prior work history:
  - `Week 5/Project 4/Project4_Output/capstone-conversation-reference.md`

## Simple summary

- `Capstone` = working Quran MCP foundation
- `capstone_final_sdk` = final chat version with OpenAI SDK
- `capstone_final_LangGraph` = final chat version with LangGraph
- `FINAL_PROJECT_COMPARISON.md` = compare the two final versions
- `PROJECT_INDEX.md` = main navigation file for everything
