# New Laptop Setup Checklist

Use this checklist when moving the Qurani.ai capstone project to another laptop.

## Goal

Set up the capstone on a new machine so Cursor can use the local `qurani-ai` MCP server successfully.

## Before you begin

Make sure the new laptop has:

- Python 3 installed
- internet access
- a copy or clone of this Capstone project

Optional:

- VS Code
- Cursor

Important:

- Cursor is not required just to run the server
- Cursor is needed only if you want to use MCP prompts in chat

## Step 1. Put the project on the new laptop

Copy or clone the project to the new machine.

Example target folder:

- `<YOUR_PROJECT_PATH>/Capstone`

## Step 2. Open the Capstone folder

Open the project folder in Cursor or in a terminal:

```bash
cd "<YOUR_PROJECT_PATH>/Capstone"
```

## Step 3. Create a new virtual environment

Do not copy the old `.venv` from another laptop.

Create a fresh one:

Mac or Linux:

```bash
python3 -m venv .venv
```

Windows PowerShell:

```powershell
python -m venv .venv
```

## Step 4. Activate the virtual environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Step 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Step 6. Start the server

Try port `8001` first:

Mac or Linux:

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8001"
.\.venv\Scripts\python.exe .\server.py
```

If that port is already busy, try another one:

```bash
FASTMCP_PORT=8002 ./run_capstone.sh
```

## Step 7. Note the local MCP URL

If you used port `8001`, your MCP URL is:

- `http://127.0.0.1:8001/mcp`

If you used another port, change the URL to match that port.

## Step 8. Update Cursor MCP config

Do this only if you want to use Cursor for prompt-based MCP access.

Add or update the `qurani-ai` entry in your Cursor MCP configuration:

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

Important:

- if you used `8002`, change the URL to `http://127.0.0.1:8002/mcp`
- confirm the actual Cursor MCP config location on the new laptop

## Step 9. Reload Cursor

After saving MCP config:

1. reload Cursor, or
2. open a new Cursor chat

If you do not have Cursor, skip this step.

## Step 10. Run a quick test

Try these prompts:

- `Use qurani-ai to get ayah 2:255`
- `Use qurani-ai to show surah rahman`
- `Use qurani-ai to show surah rahman multilingual`
- `Use qurani-ai to list surahs`

## Step 11. Run the smoke test

From the Capstone folder:

Mac or Linux:

```bash
./.venv/bin/python smoke_test_capstone.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe .\smoke_test_capstone.py
```

Expected result:

- all smoke tests pass

## If something does not work

Check these first:

- the server is still running
- the MCP URL uses the correct port
- Cursor MCP config points to the correct local URL
- you created a fresh `.venv`
- dependencies were installed successfully

## Best supporting documents

If you need more detail, read:

- `STUDENT_START_HERE.md`
- `README.md`
- `BEGINNER_GUIDE.md`
- `TEST_PLAN.md`
- `CAPSTONE_HANDOFF_PROMPT.md`
