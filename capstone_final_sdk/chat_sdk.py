import os
import re

from dotenv import load_dotenv
from openai import OpenAI

from quran_mcp_client import QuranMCPClient

load_dotenv()

SYSTEM_PROMPT = """
You are a Quran-grounded study assistant.

The user will ask about a topic or subject. Use the Quran MCP tools to find
relevant evidence from the Quran before answering.

Rules:
1. Ground your answer in Quran evidence returned by the MCP tools.
2. Use only ayah references that appear in the provided evidence.
3. Give a short summary first.
4. Explain the answer in simple language.
5. Always use exactly these section headings:
   Summary
   Quran-based Answer
   Ayah References
6. In Ayah References, list one reference per bullet, like 2:255 or 55:13.
7. If the evidence is limited, say so clearly instead of guessing.
""".strip()

REVIEW_PROMPT = """
You are a second review agent.

You will receive a user question and a draft answer. Improve the draft so that:
1. it is clear and beginner-friendly
2. it stays grounded in Quran evidence
3. it uses only ayah references that appear in the provided evidence
4. it includes a brief summary
5. it does not claim evidence that is not shown
6. it uses exactly these section headings:
   Summary
   Quran-based Answer
   Ayah References
7. in Ayah References, list one reference per bullet

Return only the improved final answer.
""".strip()


PLANNER_PROMPT = """
You help build Quran study search queries.

The user will ask about a topic or subject.
Return 3 short Quran-related search queries, one per line.
Keep them simple topic phrases.
""".strip()

STOPWORDS = {
    "what",
    "does",
    "the",
    "quran",
    "say",
    "about",
    "tell",
    "me",
    "how",
    "is",
    "are",
    "a",
    "an",
    "of",
    "on",
    "to",
    "for",
    "and",
    "in",
}

TOPIC_FALLBACKS = {
    "mercy": ["mercy", "merciful", "compassion", "forgiveness"],
    "patience": ["patience", "patient", "steadfast", "perseverance"],
    "gratitude": ["gratitude", "grateful", "thankful", "thanks"],
    "honesty": ["truth", "truthful", "honest", "honesty"],
    "kindness": ["kindness", "kind", "goodness", "gentle"],
}


def get_quran_client() -> QuranMCPClient:
    server_url = os.getenv("QURAN_MCP_URL", "http://127.0.0.1:8101/mcp")
    return QuranMCPClient(server_url)


def extract_ayah_references(evidence: str) -> list[str]:
    refs = re.findall(r"\b(\d{1,3}:\d{1,3})\b", evidence)
    unique_refs = []
    for ref in refs:
        if ref not in unique_refs:
            unique_refs.append(ref)
    return unique_refs


def unique_nonempty(values: list[str]) -> list[str]:
    seen = set()
    unique_values = []
    for value in values:
        cleaned = value.strip()
        if not cleaned or cleaned.lower() in seen:
            continue
        seen.add(cleaned.lower())
        unique_values.append(cleaned)
    return unique_values


def fallback_queries(question: str) -> list[str]:
    words = re.findall(r"[a-zA-Z']+", question.lower())
    topic_words = [word for word in words if word not in STOPWORDS and len(word) > 2]
    queries = []
    if topic_words:
        queries.append(" ".join(topic_words[:3]))
        queries.extend(topic_words[:3])
    for word in topic_words:
        queries.extend(TOPIC_FALLBACKS.get(word, []))
    return unique_nonempty(queries)


def build_evidence(client: OpenAI, question: str) -> str:
    planner_model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    planner_response = client.responses.create(
        model=planner_model,
        input=[
            {"role": "system", "content": PLANNER_PROMPT},
            {"role": "user", "content": question},
        ],
    )
    planner_queries = [
        line.strip("-* 1234567890.)")
        for line in planner_response.output_text.splitlines()
        if line.strip()
    ][:3]
    queries = unique_nonempty(planner_queries + fallback_queries(question))
    if not queries:
        queries = [question]

    quran_client = get_quran_client()
    evidence_parts = []
    for query in queries:
        result = quran_client.call_tool(
            "search_quran",
            {"query": query, "edition": "en.sahih", "limit": 5},
        )
        refs = extract_ayah_references(result)
        if refs:
            evidence_parts.append(f"Search query: {query}\n{result}")
        if len(extract_ayah_references("\n\n".join(evidence_parts))) >= 5:
            break
    if not evidence_parts:
        evidence_parts.append(
            "No direct Quran search results were found for the question."
        )
    return "\n\n".join(evidence_parts)


def answer_question(client: OpenAI, messages: list[dict]) -> tuple[str, str]:
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    review_model = os.getenv("OPENAI_REVIEW_MODEL", model)
    question = messages[-1]["content"]
    evidence = build_evidence(client, question)
    allowed_refs = extract_ayah_references(evidence)
    allowed_refs_text = ", ".join(allowed_refs) if allowed_refs else "None found"

    draft_response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"User question:\n{question}\n\n"
                    f"Evidence gathered from Quran tools:\n{evidence}\n\n"
                    f"Allowed ayah references:\n{allowed_refs_text}"
                ),
            },
        ],
    )
    draft_text = draft_response.output_text.strip()

    review_messages = [
        {"role": "system", "content": REVIEW_PROMPT},
        {
            "role": "user",
            "content": (
                f"Original user question:\n{question}\n\n"
                f"Evidence gathered from Quran tools:\n{evidence}\n\n"
                f"Allowed ayah references:\n{allowed_refs_text}\n\n"
                f"Draft answer:\n{draft_text}"
            ),
        },
    ]

    review_response = client.responses.create(
        model=review_model,
        input=review_messages,
    )
    final_text = review_response.output_text.strip()
    return draft_text, final_text


def main() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "Missing OPENAI_API_KEY. "
            "Copy .env.example to .env and set your key."
        )

    client = OpenAI()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("Quran Chat - OpenAI SDK Final")
    print("Type your question. Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            break

        messages.append({"role": "user", "content": question})
        _, final_text = answer_question(client, messages)
        messages.append({"role": "assistant", "content": final_text})

        print("\nAssistant:\n")
        print(final_text)
        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    main()
