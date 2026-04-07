# Student Start Here

This guide is for high school students or beginners with basic programming knowledge.

It assumes:

- you may be using a Windows laptop or a MacBook
- you may not have VS Code yet
- you may not have Cursor yet
- you may never have used an MCP project before

If you only read one file before using this project, read this one.

## What this project is

This project is a small local server that lets an AI tool such as Cursor ask for Quran content.

You can use it to:

- get an ayah like `2:255`
- show a surah by number like `55`
- show a surah by name like `rahman`
- show Arabic, English, and Urdu together
- list all surahs
- search surah names

## What you need before you start

You need:

- a copy of this project on your laptop
- Python 3 installed
- internet access
- a terminal program

Optional but helpful:

- VS Code
- Cursor

Important:

- You do not need VS Code to run the project.
- You do not need Cursor to edit the files.
- You do need Cursor or another MCP-compatible app if you want to use the project through AI chat prompts.

## What is a terminal

A terminal is a text window where you type commands.

On Mac:

- use the `Terminal` app

On Windows:

- use `PowerShell`

## Step 1. Install Python

## On Windows

1. Go to [python.org](https://www.python.org/downloads/).
2. Download Python 3.
3. Run the installer.
4. Very important: check the box that says `Add Python to PATH`.
5. Finish the installation.

To test:

```powershell
python --version
```

If that does not work, try:

```powershell
py --version
```

## On Mac

1. Go to [python.org](https://www.python.org/downloads/).
2. Download Python 3 for macOS.
3. Install it.

To test:

```bash
python3 --version
```

## Step 2. Decide how you will work on the project

You have 3 choices:

### Choice A. Use Cursor

Best if you want AI chat and MCP tools in one place.

### Choice B. Use VS Code

Good if you want a code editor but do not need Cursor yet.

### Choice C. Use only a terminal and any simple editor

This works too. You can still run the project and tests.

Examples of simple editors:

- Notepad on Windows
- TextEdit on Mac in plain text mode

## Step 3. Install VS Code or Cursor if you want them

## Install VS Code

Download from:

- [https://code.visualstudio.com/](https://code.visualstudio.com/)

## Install Cursor

Download from:

- [https://cursor.com/](https://cursor.com/)

If you only want to run the project and test it manually, Cursor is optional.

If you want to use prompts like:

- `Use qurani-ai to get ayah 2:255`

then Cursor is the easiest option.

## Step 4. Open the project folder

Open a terminal and go to the Capstone folder:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
```

Replace `<YOUR_PROJECT_PATH>` with the real path on your laptop.

Example:

- Windows example:
  - `C:\Users\YourName\Documents\AgenticAI-1\VS_Code\AgenticAI-1\Capstone`
- Mac example:
  - `/Users/YourName/Documents/AgenticAI-1/VS_Code/AgenticAI-1/Capstone`

## Step 5. Create the virtual environment

A virtual environment keeps project packages separate from the rest of your computer.

## On Mac

```bash
python3 -m venv .venv
```

## On Windows

```powershell
python -m venv .venv
```

If `python` does not work on Windows, try:

```powershell
py -m venv .venv
```

## Step 6. Activate the virtual environment

## On Mac

```bash
source .venv/bin/activate
```

## On Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation works, your terminal usually shows `(.venv)`.

## Step 7. Install project packages

## On Mac or Windows

```bash
pip install -r requirements.txt
```

This installs:

- `mcp`
- `httpx`

## Step 8. Start the server

## On Mac or Linux

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

## On Windows PowerShell

Because `run_capstone.sh` is a shell script for Mac/Linux, the easiest Windows method is:

```powershell
$env:FASTMCP_PORT="8001"
.\.venv\Scripts\python.exe .\server.py
```

If port `8001` is busy, use another port such as `8002`.

## Step 9. Understand what should happen

If the server starts correctly, it should run locally on a URL like:

- `http://127.0.0.1:8001/mcp`

That means:

- the server is running on your own laptop
- Cursor can connect to it
- it is not a public website

## Step 10. If you want to use the project in Cursor

You must add the MCP server to Cursor configuration.

Example MCP config:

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

Then:

1. Save the config.
2. Reload Cursor or open a new chat.
3. Test prompts.

## Step 11. Beginner prompts to try

- `Use qurani-ai to get ayah 2:255`
- `Use qurani-ai to get surah 1`
- `Use qurani-ai to show surah rahman`
- `Use qurani-ai to show surah rahman multilingual`
- `Use qurani-ai to list surahs`
- `Use qurani-ai to search surah names mulk`

## Student Prompt Library

Use these copy-paste examples when practicing with the project in Cursor.

## Easy prompts

- `Use qurani-ai to get ayah 2:255`
- `Use qurani-ai to get surah 1`
- `Use qurani-ai to show surah rahman`
- `Use qurani-ai to list surahs`

## Next-level prompts

- `Use qurani-ai to show surah rahman multilingual`
- `Use qurani-ai to get surah 55 with edition en.sahih`
- `Use qurani-ai to get surah 55 with edition ur.jalandhry`
- `Use qurani-ai to search surah names rah`

## Try-these-later prompts

- `Use qurani-ai to show surah الرحمن`
- `Use qurani-ai to search surah names رحم`
- `Use qurani-ai to get a random ayah`
- `Use qurani-ai to get juz 1`

## Prompt tips

- If you know the number, use the number.
- If you do not know the number, use the surah name.
- If one spelling does not work, try another spelling like `rahman` and `ar-rahman`.
- If you want Arabic, English, and Urdu together, use a multilingual prompt.

## Step 12. If you do not have Cursor

You can still:

- run the server
- read and edit the code
- run tests
- learn how the project works

You just will not be able to use MCP chat prompts until you install Cursor or another MCP-compatible app.

## Step 13. Run the smoke test

This is the easiest way to confirm the project works.

## On Mac

```bash
./.venv/bin/python smoke_test_capstone.py
```

## On Windows PowerShell

```powershell
.\.venv\Scripts\python.exe .\smoke_test_capstone.py
```

Expected result:

- all tests pass

## What each important file does

- `server.py` - main project code
- `run_capstone.sh` - easy launcher for Mac/Linux
- `README.md` - general project overview
- `BEGINNER_GUIDE.md` - longer beginner documentation
- `TEST_PLAN.md` - structured testing guide
- `NEW_LAPTOP_SETUP_CHECKLIST.md` - short migration checklist

## Common problems

## Problem: Python command does not work

Try:

- on Mac: `python3 --version`
- on Windows: `python --version` or `py --version`

## Problem: activation does not work on Windows

Try PowerShell instead of Command Prompt.

Use:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Problem: Cursor does not see the project

Check:

- the server is still running
- the MCP URL uses the correct port
- Cursor MCP config matches that port
- you opened a new chat after saving config

## Problem: port conflict

Try a different port:

- `8002`
- `8003`

Then update the MCP URL to match.

## Problem: you are not sure what to do next

Use this order:

1. Install Python
2. Create `.venv`
3. Activate `.venv`
4. Install dependencies
5. Start the server
6. Run the smoke test
7. Install Cursor if you want chat-based use
8. Add the MCP config
9. Test prompts

## Best next documents

After this file, read:

- `README.md`
- `BEGINNER_GUIDE.md`
- `TEST_PLAN.md`
