import os
import re
import socket
import subprocess
import sys
import time
import atexit
from typing import TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

from mcp_client import QuranMCPClient

load_dotenv()


class QuranGraphState(TypedDict, total=False):
    question: str
    search_queries: list[str]
    evidence: str
    draft_answer: str
    final_answer: str


def clean_query_line(line: str) -> str:
    return re.sub(r"^[\-\*\d\.\)\s]+", "", line).strip()


def get_models() -> tuple[ChatOpenAI, ChatOpenAI]:
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    review_model_name = os.getenv("OPENAI_REVIEW_MODEL", model_name)
    return (
        ChatOpenAI(model=model_name, temperature=0),
        ChatOpenAI(model=review_model_name, temperature=0),
    )


def get_quran_client() -> QuranMCPClient:
    server_url = os.getenv("QURAN_MCP_URL", "http://127.0.0.1:8102/mcp")
    return QuranMCPClient(server_url)


def is_port_in_use(port: int = 8102) -> bool:
    """Check if the MCP server port is already in use."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        return s.connect_ex(('127.0.0.1', port)) == 0


def start_mcp_server() -> subprocess.Popen | None:
    """Start the Quran MCP server in the background if not already running."""
    if is_port_in_use():
        print("✅ Quran MCP server is already running on port 8102")
        return None

    print("🚀 Starting Quran MCP server...")
    project_dir = os.path.dirname(__file__)
    server_path = os.path.join(project_dir, "quran_mcp_server.py")

    # Start server as background process
    env = os.environ.copy()
    env["FASTMCP_PORT"] = str(os.getenv("QURAN_MCP_PORT", "8102"))

    try:
        process = subprocess.Popen(
            [sys.executable, server_path],
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            cwd=project_dir,
        )

        # Wait for server to start
        print("   Waiting for server to initialize...")
        for _ in range(15):  # Wait up to 15 seconds
            if is_port_in_use():
                print("✅ Quran MCP server started successfully!")
                return process
            time.sleep(1)

        print(
            "⚠️  Server may have started but port check timed out. "
            "Continuing anyway..."
        )
        return process

    except Exception as e:
        print(f"❌ Failed to start MCP server: {e}")
        return None


def cleanup_server(process: subprocess.Popen | None):
    """Clean up the server process on exit."""
    if process and process.poll() is None:
        print("\n🛑 Shutting down Quran MCP server...")
        try:
            process.terminate()
            process.wait(timeout=5)
        except Exception:
            process.kill()


# Global reference for cleanup
_server_process: subprocess.Popen | None = None


def show_stage(message: str) -> None:
    print(message, flush=True)


def planner_node(state: QuranGraphState) -> QuranGraphState:
    show_stage("Planning search queries...")
    planner_model, _ = get_models()
    question = state["question"]
    prompt = f"""
You help build Quran study search queries.

User question:
{question}

Return 3 short Quran-related search queries, one per line.
Keep them simple topic phrases.
""".strip()
    response = planner_model.invoke(prompt)
    queries = [
        clean_query_line(line) for line in response.content.splitlines()
    ]
    queries = [query for query in queries if query][:3]
    if not queries:
        queries = [question]
    query_label = "query" if len(queries) == 1 else "queries"
    show_stage(f"Planned {len(queries)} search {query_label}.")
    return {"search_queries": queries}


def retrieval_node(state: QuranGraphState) -> QuranGraphState:
    show_stage("Retrieving Quran evidence...")
    client = get_quran_client()
    evidence_parts = []
    for index, query in enumerate(state["search_queries"], start=1):
        show_stage(
            "  Searching query "
            f"{index}/{len(state['search_queries'])}: {query}"
        )
        result = client.call_tool(
            "search_quran",
            {"query": query, "edition": "en.sahih", "limit": 5},
        )
        evidence_parts.append(f"Search query: {query}\n{result}")
    show_stage("Finished retrieving evidence.")
    return {"evidence": "\n\n".join(evidence_parts)}


def draft_node(state: QuranGraphState) -> QuranGraphState:
    show_stage("Drafting answer from retrieved evidence...")
    draft_model, _ = get_models()
    prompt = f"""
You are a Quran-grounded answering agent.

User question:
{state['question']}

Evidence gathered from Quran tools:
{state['evidence']}

Write an answer with these sections:
1. Summary
2. Quran-based answer
3. Ayah References

Only use the evidence shown above.
""".strip()
    response = draft_model.invoke(prompt)
    show_stage("Draft complete.")
    return {"draft_answer": response.content}


def review_node(state: QuranGraphState) -> QuranGraphState:
    show_stage("Reviewing and refining final answer...")
    _, review_model = get_models()
    prompt = f"""
You are a second review agent.

Improve this draft answer so it is:
- clearer for beginners
- properly grounded in Quran evidence
- explicit about ayah references
- short enough to read easily

Original question:
{state['question']}

Evidence:
{state['evidence']}

Draft answer:
{state['draft_answer']}

Return only the improved final answer.
""".strip()
    response = review_model.invoke(prompt)
    show_stage("Review complete.")
    return {"final_answer": response.content}


def build_graph():
    graph = StateGraph(QuranGraphState)
    graph.add_node("planner", planner_node)
    graph.add_node("retrieve", retrieval_node)
    graph.add_node("draft", draft_node)
    graph.add_node("review", review_node)
    graph.add_edge(START, "planner")
    graph.add_edge("planner", "retrieve")
    graph.add_edge("retrieve", "draft")
    graph.add_edge("draft", "review")
    graph.add_edge("review", END)
    return graph.compile()


def main() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "Missing OPENAI_API_KEY. "
            "Copy .env.example to .env and set your key."
        )

    # Ensure MCP server is running before starting chat
    global _server_process
    _server_process = start_mcp_server()
    if _server_process:
        atexit.register(cleanup_server, _server_process)

    graph = build_graph()

    print("\n" + "=" * 60)
    print("Quran Chat - LangGraph Final (Auto Server Management)")
    print("The MCP server will be started automatically if not running.")
    print("Type your question. Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            break

        print("Working through the graph...")
        try:
            result = graph.invoke({"question": question})
            print("\nAssistant:\n")
            print(result.get("final_answer", "No answer generated."))
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print(
                "Make sure the Quran MCP server is running "
                "or check your API key."
            )
        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Chat session ended by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
    finally:
        # Ensure cleanup runs
        cleanup_server(_server_process)
