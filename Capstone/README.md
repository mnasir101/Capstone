# Qurani.ai MCP Server

This project is a local Model Context Protocol (MCP) server built with `FastMCP`. It lets Cursor or another MCP-compatible client query Quran data through the live Qurani API.

## Who This README Is For

This README is for:

- students with basic programming knowledge
- beginners on Windows laptops or MacBooks
- users who may not have VS Code or Cursor installed yet
- anyone who wants a quick technical overview before reading the longer guides

If you are a complete beginner, read:

- `STUDENT_START_HERE.md`
- `BEGINNER_GUIDE.md`

## What It Can Do

- Get a specific ayah by reference
- Get a full surah by number
- Get a full surah by name or number
- Get a multilingual surah view in Arabic, English, and Urdu
- List all surahs
- Search surah names by partial English or Arabic text
- Get a random ayah
- Get a Juz
- Summarize the complete Quran metadata

## Project Files

- `server.py` - MCP server and tool implementations
- `run_capstone.sh` - one-command launcher
- `requirements.txt` - Python dependencies
- `STUDENT_START_HERE.md` - student-first setup and usage guide
- `BEGINNER_GUIDE.md` - beginner-friendly setup and usage guide
- `TEST_PLAN.md` - manual and automated test plan
- `smoke_test_capstone.py` - lightweight regression smoke test

## Using On Another Laptop

Yes, you can use this project on another laptop, but not every command in this README can be copied exactly as-is.

These items are machine-specific and must be updated on the new laptop:

- the project folder path
- the local MCP port if `8001` is not the port you want to use
- the Cursor MCP configuration if the config file location is different on that machine
- the Python virtual environment, which should be recreated on the new laptop instead of copied

Before using this project on another laptop:

1. Copy or clone the project to the new laptop.
2. Replace any old absolute path with the new project path.
3. Create a fresh `.venv` on the new laptop.
4. Reinstall dependencies with `pip install -r requirements.txt`.
5. Start the server on your preferred free port.
6. Update the Cursor MCP config to match that new port and path setup.

## Requirements

- Python 3
- Internet access, because the project calls the live Qurani API
- Cursor or another MCP-compatible client if you want interactive tool use

Optional but helpful:

- VS Code
- Cursor

Important:

- you do not need VS Code to run the project
- you do not need Cursor to edit the files
- you do need Cursor or another MCP client if you want prompt-based usage

## Dependencies

Install:

```bash
pip install -r requirements.txt
```

Current dependencies:

- `mcp`
- `httpx`

## Recommended Setup

First-time student setup:

1. Install Python 3.
2. Put the Capstone folder on your laptop.
3. Open a terminal.
4. Go to the project folder.
5. Create and activate a virtual environment.
6. Install dependencies.
7. Start the server.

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

If `python` does not work on Windows, try `py -m venv .venv`.

## Run The Server

The simplest start command is:

```bash
FASTMCP_PORT=8001 ./run_capstone.sh
```

Windows PowerShell alternative:

```powershell
$env:FASTMCP_PORT="8001"
.\.venv\Scripts\python.exe .\server.py
```

Why `8001`?

- Port `8000` was already occupied on this machine during setup.
- The launcher and server support a custom port through `FASTMCP_PORT`.

The expected local MCP URL is:

- `http://127.0.0.1:8001/mcp`

If you choose another port on a different laptop, replace `8001` everywhere in:

- your startup command
- your Cursor MCP configuration
- your own notes or helper scripts

## Cursor MCP Configuration

Use HTTP MCP configuration like this:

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

After updating MCP config:

1. Save the config.
2. Reload Cursor or open a new chat.
3. Test the server with a prompt such as `Use qurani-ai to get ayah 2:255`.

On another laptop, confirm where Cursor stores MCP config on that machine. On many macOS setups it is `~/.cursor/mcp.json`, but do not assume that without checking.

If you do not have Cursor yet:

- you can still run the server
- you can still run the smoke test
- you can still read and edit the code
- install Cursor later when you are ready for MCP chat use

## Available Tools

### `get_ayah`

Get a specific ayah by reference.

Parameters:

- `reference` - ayah reference like `2:255`
- `edition` - optional edition, default `quran-uthmani`

### `get_surah`

Get a complete surah by number.

Parameters:

- `surah_number` - surah number from `1` to `114`
- `edition` - optional edition, default `quran-uthmani`

### `get_surah_multilingual`

Get a surah with Arabic, English, and Urdu side by side.

Parameters:

- `surah_number`
- `arabic_edition` - default `quran-simple`
- `english_edition` - default `en.sahih`
- `urdu_edition` - default `ur.jalandhry`

### `show_surah`

Show a surah by number or name.

Examples of accepted `query` values:

- `55`
- `rahman`
- `ar-rahman`
- `الرحمن`

Parameters:

- `query`
- `multilingual` - optional boolean
- `edition`
- `arabic_edition`
- `english_edition`
- `urdu_edition`

### `list_surahs`

List all surah numbers with Arabic and English names.

### `search_surah_names`

Search surahs by partial Arabic or English name.

Parameters:

- `query`
- `limit` - optional result limit, default `10`

### `get_random_ayah`

Get a random ayah.

Parameters:

- `edition` - optional edition, default `quran-uthmani`

### `get_juz`

Get a Juz by number.

Parameters:

- `juz_number` - from `1` to `30`
- `edition` - optional edition, default `quran-uthmani`

### `get_complete_quran`

Return a summary for the complete Quran in the requested edition.

Parameters:

- `edition` - optional edition, default `quran-uthmani`

## Example Prompts

- `Use qurani-ai to get ayah 2:255`
- `Use qurani-ai to get surah 1`
- `Use qurani-ai to show surah rahman`
- `Use qurani-ai to show surah rahman multilingual`
- `Use qurani-ai to list surahs`
- `Use qurani-ai to search surah names mulk`
- `Use qurani-ai to get a random ayah`
- `Use qurani-ai to get juz 1`

## API Notes

The current working Qurani gateway base URL used by this project is:

- `https://api.qurani.ai/gw/qh/v1`

Important:

- Earlier `/v1/...` routes were no longer working and were replaced with the gateway path above.
- Translation routes for surahs use edition-aware paths such as `/surah/{number}/{edition}`.

For official docs, see [Qurani.ai Documentation](https://qurani.ai/en/docs).

## Arabic Readability Note

For multilingual output, this project defaults Arabic to `quran-simple`.

Reason:

- it is usually easier for many Urdu readers than the more heavily marked `quran-uthmani`
- the MCP server cannot directly control Cursor's display font

## Testing

Run the smoke test:

```bash
./.venv/bin/python smoke_test_capstone.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe .\smoke_test_capstone.py
```

See:

- `TEST_PLAN.md` for manual and structured testing
- `BEGINNER_GUIDE.md` for beginner-friendly setup and usage

## Troubleshooting

### I do not have VS Code or Cursor

That is okay.

You can still:

- install Python
- create `.venv`
- install dependencies
- run the server
- run the smoke tests
- edit files in another editor

If you want AI chat prompts with MCP later, install Cursor and then add the MCP config.

### Virtual environment missing

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Do this on every new laptop. Do not rely on copying an existing `.venv` folder from another machine.

### Cursor cannot see `qurani-ai`

Check:

- the server is still running
- the MCP config points to `http://127.0.0.1:8001/mcp`
- you opened a new chat or reloaded Cursor

### Port conflict

Try another port:

```bash
FASTMCP_PORT=8002 ./run_capstone.sh
```

Then update your MCP config URL to match.

## Portability Checklist

When moving this capstone to another laptop, update these values:

- `cd "<YOUR_PROJECT_PATH>/Capstone"`
- `http://127.0.0.1:<YOUR_PORT>/mcp`
- any copied notes or prompts that still mention the old machine path
- any Cursor MCP config entries that still reference the old laptop

## Development Notes

- New tools should be added in `server.py` with `@mcp.tool()`.
- Keep changes small and verify against the live Qurani API when route behavior changes.
- If tool behavior changes, update:
  - `README.md`
  - `BEGINNER_GUIDE.md`
  - `TEST_PLAN.md`