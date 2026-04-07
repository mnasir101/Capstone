# Student Start Here - SDK Version

This version uses the OpenAI SDK.

## What you need

- Python 3
- an OpenAI API key
- internet access
- this project folder on your laptop

## Step 1. Create the virtual environment

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_sdk"
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_sdk"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Step 2. Install packages

```bash
pip install -r requirements.txt
```

## Step 3. Create the environment file

Mac or Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Then open `.env` and add your `OPENAI_API_KEY`.

## Step 4. Start the Quran MCP server

Mac or Linux:

```bash
QURAN_MCP_PORT=8101 ./run_quran_mcp_server.sh
```

Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8101"
.\.venv\Scripts\python.exe .\quran_mcp_server.py
```

## Step 5. Start the chat app

Open a second terminal in the same folder.

Mac or Linux:

```bash
source .venv/bin/activate
python chat_sdk.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python .\chat_sdk.py
```

## Questions to try

- `What does the Quran say about mercy?`
- `What does the Quran say about patience?`
- `What does the Quran say about honesty?`

## What makes this the final-capstone style version

- it is a real chat app
- it uses MCP tools from a Quran server
- it gives Quran-based answers
- it includes ayah references
- it uses a second review agent to improve the answer
