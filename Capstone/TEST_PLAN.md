# Qurani.ai Capstone Test Plan

## Purpose

This test plan helps you verify that the Qurani.ai capstone project works correctly after setup, after code changes, and before future enhancements.

It is written for a beginner, so it includes:

- what to test
- how to test it
- what result to expect
- one simple smoke test script you can run

## Project under test

- Project path: `VS_Code/AgenticAI-1/Capstone`
- Main server file: `server.py`
- Launcher file: `run_capstone.sh`
- Default local MCP URL: `http://127.0.0.1:8001/mcp`

## Test objectives

- Confirm the Python environment is usable.
- Confirm the MCP server starts correctly.
- Confirm the Qurani API integration works.
- Confirm the core tools return valid results.
- Confirm the name-based surah lookup works.
- Confirm multilingual output works.
- Confirm search and list tools behave as expected.

## Test types

### 1. Setup tests

These confirm that the environment and dependencies are ready.

### 2. Functional tests

These confirm that each main tool returns the right kind of response.

### 3. Integration tests

These confirm Cursor can talk to the running local MCP server.

### 4. Regression tests

These are the tests to rerun after any future enhancement.

## Preconditions

Before testing, make sure:

- Python is installed.
- The project virtual environment exists at `VS_Code/AgenticAI-1/Capstone/.venv`.
- Dependencies are installed from `requirements.txt`.
- Cursor MCP config points to `http://127.0.0.1:8001/mcp`.

## Quick test workflow

### Option A: Manual testing in Cursor

1. Start the server:

```bash
cd "/Users/muhammadnasir/Documents/2026_MyProTraining/projects/AgenticAI-1/VS_Code/AgenticAI-1/Capstone"
FASTMCP_PORT=8001 ./run_capstone.sh
```

2. Open a new Cursor chat.
3. Run the prompts from the test cases below.

### Option B: Run the smoke test script

```bash
cd "/Users/muhammadnasir/Documents/2026_MyProTraining/projects/AgenticAI-1/VS_Code/AgenticAI-1/Capstone"
./.venv/bin/python smoke_test_capstone.py
```

## Manual test cases

## TC-01 Server start

- Goal: Confirm the local MCP server starts.
- Steps:
  - Run `FASTMCP_PORT=8001 ./run_capstone.sh`
- Expected result:
  - The server starts without crashing.
  - It reports a local MCP URL like `http://127.0.0.1:8001/mcp`.

## TC-02 Ayah lookup

- Goal: Confirm ayah lookup works.
- Prompt:
  - `Use qurani-ai to get ayah 2:255`
- Expected result:
  - A non-error response containing Ayah 2:255 text.

## TC-03 Surah lookup by number

- Goal: Confirm numeric surah lookup works.
- Prompt:
  - `Use qurani-ai to get surah 1`
- Expected result:
  - Surah 1 is returned.

## TC-04 Surah lookup by name

- Goal: Confirm name-based lookup works.
- Prompt:
  - `Use qurani-ai to show surah rahman`
- Expected result:
  - Surah 55 is returned.

## TC-05 Surah lookup by Arabic name

- Goal: Confirm Arabic-name lookup works.
- Prompt:
  - `Use qurani-ai to show surah الرحمن`
- Expected result:
  - Surah 55 is returned.

## TC-06 Multilingual surah output

- Goal: Confirm multilingual formatting works.
- Prompt:
  - `Use qurani-ai to show surah rahman multilingual`
- Expected result:
  - The response includes `AR:`, `EN:`, and `UR:` lines for ayahs.

## TC-07 English translation via `get_surah`

- Goal: Confirm English surah translation works.
- Prompt:
  - `Use qurani-ai to get surah 55 with edition en.sahih`
- Expected result:
  - English translation is returned instead of Arabic-only output.

## TC-08 Urdu translation via `get_surah`

- Goal: Confirm Urdu surah translation works.
- Prompt:
  - `Use qurani-ai to get surah 55 with edition ur.jalandhry`
- Expected result:
  - Urdu translation is returned.

## TC-09 List all surahs

- Goal: Confirm surah listing works.
- Prompt:
  - `Use qurani-ai to list surahs`
- Expected result:
  - A numbered list of surahs appears.

## TC-10 Partial English search

- Goal: Confirm partial search works.
- Prompt:
  - `Use qurani-ai to search surah names rah`
- Expected result:
  - `Ar-Rahmaan` appears near the top, ideally first.

## TC-11 Partial Arabic search

- Goal: Confirm Arabic fragment search works.
- Prompt:
  - `Use qurani-ai to search surah names رحم`
- Expected result:
  - `Ar-Rahmaan` appears in the results.

## TC-12 Random ayah

- Goal: Confirm random ayah retrieval works.
- Prompt:
  - `Use qurani-ai to get a random ayah`
- Expected result:
  - A non-error ayah response appears.

## TC-13 Juz retrieval

- Goal: Confirm Juz lookup works.
- Prompt:
  - `Use qurani-ai to get juz 1`
- Expected result:
  - Juz 1 content is returned.

## TC-14 Error handling for invalid surah

- Goal: Confirm invalid input is handled safely.
- Prompt:
  - `Use qurani-ai to show surah 999`
- Expected result:
  - A readable error message appears.

## Automated smoke tests

The file `smoke_test_capstone.py` performs a lightweight verification of the most important project functions:

- `get_ayah`
- `get_surah`
- `get_surah_multilingual`
- `show_surah`
- `list_surahs`
- `search_surah_names`
- `get_random_ayah`
- `get_juz`

## Pass criteria

The project is considered working if:

- the server starts successfully
- the smoke test script completes without failures
- Cursor can call the MCP tools
- core prompts return useful results instead of errors

## When to rerun this test plan

Rerun these tests:

- after editing `server.py`
- after changing MCP configuration
- after changing route logic or tool names
- after changing translation behavior
- before submitting the capstone
- after long breaks when you need to confirm the project still works

## Known testing limitations

- The project depends on the live external Qurani API, so failures may come from the external service and not only from your code.
- Cursor chat rendering controls the visible font, so font presentation is not fully testable from the MCP server itself.
