# Capstone Handoff Prompt

Use the prompt below when you want another AI assistant, future Cursor chat, or collaborator to understand this capstone project quickly and continue work safely.

## Reusable prompt

```text
You are helping with my Qurani.ai capstone project.

Project path:
<YOUR_PROJECT_PATH>/Capstone

Please read and use these files first:
- server.py
- run_capstone.sh
- BEGINNER_GUIDE.md
- TEST_PLAN.md
- smoke_test_capstone.py
- <YOUR_REFERENCE_DOC_PATH>/capstone-conversation-reference.md

Project summary:
- This is a local MCP server built with FastMCP.
- It connects Cursor to live Quran data from the Qurani API.
- The current working API base URL is:
  https://api.qurani.ai/gw/qh/v1
- The current local MCP URL is:
  http://127.0.0.1:8001/mcp
- The launcher script is:
  run_capstone.sh
- The project uses a local Python virtual environment in:
  .venv

Dependencies:
- mcp
- httpx

Current setup and run instructions:
1. Open a terminal in the Capstone folder.
2. If needed, create the virtual environment:
   python3 -m venv .venv
3. Activate it:
   source .venv/bin/activate
4. Install dependencies:
   pip install -r requirements.txt
5. Start the server:
   FASTMCP_PORT=8001 ./run_capstone.sh

Cursor MCP configuration:
Use an HTTP MCP server entry pointing to:
http://127.0.0.1:8001/mcp

If this project is moved to another laptop:
- replace `<YOUR_PROJECT_PATH>` with the actual path on that machine
- replace `<YOUR_REFERENCE_DOC_PATH>` with the folder that contains the reference docs
- confirm the MCP config file location on that laptop
- recreate `.venv` on that machine instead of copying it
- change the MCP port if `8001` is not the chosen port there

Main implemented capabilities:
- get_ayah(reference, edition="quran-uthmani")
- get_surah(surah_number, edition="quran-uthmani")
- get_surah_multilingual(surah_number, arabic_edition="quran-simple", english_edition="en.sahih", urdu_edition="ur.jalandhry")
- show_surah(query, multilingual=False, ...)
- list_surahs()
- search_surah_names(query, limit=10)
- get_random_ayah(edition="quran-uthmani")
- get_juz(juz_number, edition="quran-uthmani")

Important implementation decisions:
- The older Qurani API routes under /v1/... were not working and were updated to the gateway base path under /gw/qh/v1.
- Port 8000 was already occupied on my machine during setup, so the project currently uses port 8001.
- For multilingual surah output, Arabic defaults to quran-simple because it is easier for many Urdu readers than quran-uthmani.
- Cursor controls the display font, so the server cannot directly force an Urdu-style Arabic font in the chat window.
- Surah lookup by name supports English, Arabic, and common spelling variants such as rahman, ar-rahman, and الرحمن.
- Partial surah-name search has ranking logic so stronger matches appear first.

What I need from you:
- First, understand the existing project before changing it.
- Do not break the current working tools.
- Preserve both lookup styles:
  - by surah number
  - by surah name
- Preserve multilingual support.
- Prefer small, safe changes over big rewrites.
- If you add new tools, keep them consistent with the current naming style.
- If you update routes or API usage, verify them against the live Qurani API.
- If you make code changes, run or update the smoke tests.
- If documentation becomes outdated, update BEGINNER_GUIDE.md and TEST_PLAN.md.

Testing expectations:
- Manual test prompts are documented in TEST_PLAN.md.
- Run the automated smoke checks with:
  ./.venv/bin/python smoke_test_capstone.py

Beginner-user expectations:
- Setup instructions should stay simple and copy-paste friendly.
- Explanations should avoid unnecessary jargon.
- User prompts should be shown with concrete examples.

Before making any enhancement:
1. Summarize the current system state.
2. Identify which tool(s) the enhancement affects.
3. Explain the smallest safe change.
4. Implement it.
5. Re-test affected functionality.
6. Update docs if behavior changed.
```

## When to use this prompt

Use this prompt when:

- starting a new Cursor chat for this project
- asking another AI to continue the capstone work
- returning after a break and wanting fast context
- requesting enhancements while preserving current behavior

## Notes

- This prompt is intentionally detailed so that a beginner or future assistant can pick up the project with minimal confusion.
- Pair this prompt with `BEGINNER_GUIDE.md` for setup and `TEST_PLAN.md` for validation.
