# Student Start Here - LangGraph Version

This version uses LangGraph.

## What you need

- Python 3
- an OpenAI API key
- internet access
- this project folder on your laptop

## Step 1. Create the virtual environment

Mac or Linux:

```bash
cd "<YOUR_PROJECT_PATH>/capstone_final_LangGraph"
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
cd "<YOUR_PROJECT_PATH>\capstone_final_LangGraph"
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

## Step 4. Fastest way to run

If your virtual environment is active, the simplest command is:

```bash
python langgraph_chat.py
```

This chat app now auto-starts the local Quran MCP server if it is not already running.

It also prints stage progress so you can see when it is:

- planning
- retrieving Quran evidence
- drafting
- reviewing

## Step 5. Optional manual server start

Mac or Linux:

```bash
QURAN_MCP_PORT=8102 ./run_quran_mcp_server.sh
```

Windows PowerShell:

```powershell
$env:FASTMCP_PORT="8102"
.\.venv\Scripts\python.exe .\quran_mcp_server.py
```

## Step 6. Start the LangGraph chat app manually

Open a second terminal in the same folder.

Mac or Linux:

```bash
source .venv/bin/activate
python langgraph_chat.py
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python .\langgraph_chat.py
```

Use the manual two-terminal flow only if you want separate control over the server process.

## Questions to try

- `What does the Quran say about forgiveness?`
- `What does the Quran teach about patience?`
- `What does the Quran say about justice?`

## What makes this the final-capstone style version

- it is a real chat workflow
- it uses LangGraph
- it uses MCP tools from a Quran server
- it gives Quran-based answers
- it includes ayah references
- it uses a review step to improve the answer
