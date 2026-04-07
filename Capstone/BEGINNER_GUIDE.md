# Qurani.ai Capstone Beginner Guide

## What this project is

This capstone project is a local MCP server that lets Cursor or another MCP-compatible client query Quran content through simple tools.

In plain words:

- you start the local server on your computer
- Cursor connects to it
- you ask for ayahs, surahs, Juz, translations, or surah searches
- the server gets data from the live Qurani API and returns it back to Cursor

## Who this guide is for

This guide is written for:

- technical beginners who need help with setup and installation
- new users who only want to run and use the project
- future-you when you come back and want an easy restart path
- high school students with basic computer programming knowledge
- Windows laptop users
- MacBook users
- students who may not have VS Code or Cursor yet

If you are starting from zero, read this file together with:

- `STUDENT_START_HERE.md`

## Project location

Main project folder:

- `VS_Code/AgenticAI-1/Capstone`

Main files:

- `server.py` — the MCP server and all tool logic
- `run_capstone.sh` — one-command launcher
- `requirements.txt` — Python dependencies
- `TEST_PLAN.md` — testing guide
- `smoke_test_capstone.py` — quick automated smoke test

## Using This On Another Laptop

Yes, you can use this project on another laptop, but you must update the machine-specific parts of the instructions.

The biggest things that change from one laptop to another are:

- the full folder path where the project is stored
- the local port you choose for the MCP server
- the Cursor MCP configuration location or existing config contents
- the Python environment, which should be recreated on the new machine

Important:

- do not copy the old `.venv` from one laptop to another
- create a fresh `.venv` on the new laptop
- reinstall dependencies on the new laptop
- update any path examples that still point to the old computer

## What this project can do right now

- Get a specific ayah by reference
- Get a full surah by number
- Get a full surah by number or name
- Show a surah in Arabic, English, and Urdu together
- List all surahs
- Search surah names by partial English or Arabic text
- Get a random ayah
- Get a Juz

## System requirements

You need:

- macOS, Linux, or Windows with Python 3 installed
- internet access, because the project calls the live Qurani API
- Cursor with MCP enabled if you want to use the project inside Cursor

Optional:

- VS Code for editing files
- Cursor for MCP chat-based use

Important:

- if you do not have VS Code, you can still work on the project
- if you do not have Cursor, you can still run the server and tests
- Cursor is mainly needed for prompt-based MCP usage

## Python dependencies

This project uses only:

- `mcp`
- `httpx`

They are installed from:

- `requirements.txt`

## How the system works

## High-level flow

1. You start the local server from the Capstone folder.
2. The server runs on a local port, usually `8001` in your setup.
3. Cursor connects to the local MCP URL.
4. You ask Cursor to use `qurani-ai`.
5. The capstone server calls the Qurani API.
6. The result comes back into Cursor.

## Current local MCP URL

The working local URL used in this project is:

- `http://127.0.0.1:8001/mcp`

## Important note about port 8000

Port `8000` was already busy on your machine during setup, so this project was configured to use `8001`.

That is why most commands in this guide use:

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

## Step-by-step installation and setup

## Step 1. Open the project folder

Open this folder in Cursor, VS Code, or in a terminal:

- `VS_Code/AgenticAI-1/Capstone`

On another laptop, this folder may exist in a different parent directory. Use the actual path on that machine.

## Step 2. Create the virtual environment

If `.venv` does not already exist, run:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
python3 -m venv .venv
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\Capstone"
python -m venv .venv
```

If `python` does not work on Windows, try:

```powershell
py -m venv .venv
```

## Step 3. Activate the virtual environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If it worked, your terminal usually shows `(.venv)`.

## Step 4. Install dependencies

Run:

```bash
pip install -r requirements.txt
```

## Step 5. Start the server

On macOS or Linux:

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

On Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8001"
.\.venv\Scripts\python.exe .\server.py
```

If it starts correctly, it should announce a local MCP URL similar to:

- `http://127.0.0.1:8001/mcp`

On another laptop, you may decide to use a different port such as `8000` or `8002`. If you do, update the MCP config to use the same port.

## Step 6. Configure Cursor MCP

Only do this step if you want to use the project inside Cursor.

Make sure your Cursor MCP config includes:

```json
{
  "mcpServers": {
    "qurani-ai": {
      "type": "http",
      "url": "http://127.0.0.1:8001/mcp"
    }
  }
}
```

In your environment this was previously set in:

- `~/.cursor/mcp.json`

On another laptop:

- this path may still be correct if it is also a macOS Cursor setup
- but you should verify it instead of assuming it
- if the MCP config file location is different, use the correct one for that machine

## Step 7. Open a new Cursor chat

After saving MCP config:

1. reload Cursor or open a new chat
2. test with a simple prompt

Example:

- `Use qurani-ai to get ayah 2:255`

## Simple user guide

## Easiest way to use this project

1. Start the server:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
FASTMCP_PORT=8001 ./run_capstone.sh
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\Capstone"
$env:FASTMCP_PORT="8001"
.\.venv\Scripts\python.exe .\server.py
```

2. If you have Cursor, open Cursor.
3. Open a new chat.
4. Ask Cursor to use `qurani-ai`.

If you do not have Cursor yet, skip the chat steps and run the smoke test instead.

## Example prompts for beginners

### Get one ayah

- `Use qurani-ai to get ayah 2:255`

### Get one surah by number

- `Use qurani-ai to get surah 1`

### Get one surah by name

- `Use qurani-ai to show surah rahman`

### Get one surah with Arabic, English, and Urdu

- `Use qurani-ai to show surah rahman multilingual`

### List all surahs

- `Use qurani-ai to list surahs`

### Search for a surah name

- `Use qurani-ai to search surah names mulk`

### Get a random ayah

- `Use qurani-ai to get a random ayah`

### Get Juz 1

- `Use qurani-ai to get juz 1`

## Prompt Library

This section gives ready-to-use prompt examples for different skill levels.

## Beginner prompts

Use these when you are first learning the project.

- `Use qurani-ai to get ayah 2:255`
- `Use qurani-ai to get surah 1`
- `Use qurani-ai to show surah rahman`
- `Use qurani-ai to list surahs`
- `Use qurani-ai to get a random ayah`

## Intermediate prompts

Use these when you want more than a basic lookup.

- `Use qurani-ai to show surah rahman multilingual`
- `Use qurani-ai to get surah 55 with edition en.sahih`
- `Use qurani-ai to get surah 55 with edition ur.jalandhry`
- `Use qurani-ai to search surah names mulk`
- `Use qurani-ai to search surah names رحم`
- `Use qurani-ai to show surah ar-rahman`

## Advanced prompts

Use these when you understand the tool options better.

- `Use qurani-ai to show surah 55 multilingual with Arabic quran-simple, English en.sahih, and Urdu ur.jalandhry`
- `Use qurani-ai to show surah الرحمن multilingual`
- `Use qurani-ai to search surah names rah with limit 5`
- `Use qurani-ai to get ayah 55:13`
- `Use qurani-ai to compare surah 55 in Arabic and English`

## Prompt tips

- If you know the surah number, use it directly for the most reliable lookup.
- If you do not know the number, use the surah name.
- If the surah name spelling is slightly different, try another spelling like `rahman` or `ar-rahman`.
- If you want Arabic, English, and Urdu together, use the multilingual prompt style.

## User quick reference

## Main tools

- `get_ayah` — get one ayah by reference like `2:255`
- `get_surah` — get one full surah by number
- `get_surah_multilingual` — get Arabic, English, and Urdu together
- `show_surah` — get a surah by name or number
- `list_surahs` — list all surahs
- `search_surah_names` — find surahs by partial name
- `get_random_ayah` — get a random ayah
- `get_juz` — get a Juz

## Common examples

- `2:255` means Surah 2, Ayah 255
- `55` means Surah Ar-Rahman
- `rahman` can resolve to Surah 55
- `الرحمن` can also resolve to Surah 55

## System documentation

## Main implementation details

The MCP server is implemented in `server.py`.

Key design points:

- The server uses `FastMCP`.
- The live Qurani API base URL is:
  - `https://api.qurani.ai/gw/qh/v1`
- The project includes helper functions to:
  - fetch JSON
  - fetch surah data
  - normalize surah names
  - resolve surahs by number or name
- The multilingual tool uses:
  - Arabic: `quran-simple`
  - English: `en.sahih`
  - Urdu: `ur.jalandhry`

## Why Arabic uses `quran-simple` in multilingual mode

The user requested Arabic that is easier for Urdu readers.

Because the MCP server cannot control Cursor's chat font directly, the project uses a simpler Arabic edition for multilingual output:

- `quran-simple`

This is a content-level choice, not a font-level change.

## Known limitations

- Cursor controls the final displayed font in chat.
- The project depends on the live Qurani API, so internet access is required.
- If the external API changes again, the routes in `server.py` may need future updates.
- `README.md` may still need a future refresh so it matches the current implementation exactly.

## Troubleshooting

## Problem: `python` or `python3` not found

Use the Python interpreter installed on your machine, usually:

```bash
python3 --version
```

On Windows, also try:

```powershell
python --version
```

or:

```powershell
py --version
```

## Problem: `.venv` does not exist

Create it:

```bash
python3 -m venv .venv
```

## Problem: `ModuleNotFoundError`

Usually this means:

- the virtual environment was not activated
- or dependencies were not installed

Fix:

On macOS or Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Problem: Cursor cannot find `qurani-ai`

Check:

- the server is still running
- Cursor MCP config contains the `qurani-ai` entry
- the MCP URL points to `http://127.0.0.1:8001/mcp`
- you opened a new chat or reloaded Cursor after changing MCP config

On another laptop, also check that the config is not still pointing to the old laptop's path or old port.

## Problem: local port conflict

If `8001` is also busy, you can try another port:

```bash
FASTMCP_PORT=8002 ./run_capstone.sh
```

If you do that, also update the MCP config URL to match.

## How to test the project

Manual testing instructions are in:

- `TEST_PLAN.md`

Automated smoke testing:

On macOS or Linux:

```bash
./.venv/bin/python smoke_test_capstone.py
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe .\smoke_test_capstone.py
```

## Best files to review when learning the project

- `server.py`
- `run_capstone.sh`
- `TEST_PLAN.md`
- `smoke_test_capstone.py`
- `previous-session-review-notes.md`
- `capstone-conversation-reference.md`

## Best restart command

Use this command whenever you come back to the project:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
FASTMCP_PORT=8001 ./run_capstone.sh
```

## New Laptop Migration Checklist

If you move this capstone to another laptop, do these steps:

1. Copy or clone the project to the new laptop.
2. Replace old absolute paths in your notes with the new project path.
3. Create a new virtual environment:

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\Capstone"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

4. Start the server on a free port:

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

5. Update the Cursor MCP config URL to match the chosen port.
6. Open a new Cursor chat and test with:
   - `Use qurani-ai to get ayah 2:255`
   - `Use qurani-ai to show surah rahman`
