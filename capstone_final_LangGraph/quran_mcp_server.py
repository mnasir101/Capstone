import os
import re
import unicodedata
from functools import lru_cache

import httpx
from mcp.server.fastmcp import FastMCP

API_BASE_URL = "https://api.qurani.ai/gw/qh/v1"

mcp = FastMCP(
    "Quran MCP Server - LangGraph Final",
    host=os.getenv("FASTMCP_HOST", "127.0.0.1"),
    port=int(os.getenv("FASTMCP_PORT", "8102")),
)


def fetch_json(url: str, params: dict | None = None, timeout: int = 15) -> dict:
    response = httpx.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    return response.json()


def normalize_surah_name(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).strip().lower()
    value = value.replace("surah", "").replace("sura", "").replace("سورة", "")
    value = value.replace("&", " and ")
    value = re.sub(r"['`’]", "", value)
    value = re.sub(r"[^\w\s\u0600-\u06FF-]", " ", value)
    value = value.replace("-", " ")
    value = re.sub(r"\b(al|ar|an|as|ad|at|az|ash|adh)\b", " ", value)
    value = re.sub(r"\b(the|of|and)\b", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def latin_surah_skeleton(value: str) -> str:
    value = normalize_surah_name(value)
    value = re.sub(r"[aeiou]", "", value)
    value = re.sub(r"(.)\1+", r"\1", value)
    return value


@lru_cache(maxsize=1)
def get_surah_catalog() -> list[dict]:
    return fetch_json(f"{API_BASE_URL}/quran/quran-simple", timeout=30)["data"]["surahs"]


def resolve_surah_query(query: str) -> int:
    query = query.strip()
    if query.isdigit():
        number = int(query)
        if 1 <= number <= 114:
            return number
        raise ValueError("Surah number must be between 1 and 114")

    normalized_query = normalize_surah_name(query)
    skeleton_query = latin_surah_skeleton(query)

    for surah in get_surah_catalog():
        candidates = {
            str(surah["number"]),
            normalize_surah_name(surah["englishName"]),
            normalize_surah_name(surah["englishNameTranslation"]),
            normalize_surah_name(surah["name"]),
            normalize_surah_name(surah["name"].replace("سورة", "").strip()),
        }
        skeletons = {latin_surah_skeleton(candidate) for candidate in candidates}
        if normalized_query in candidates or skeleton_query in skeletons:
            return surah["number"]

    raise ValueError(f"Could not resolve surah query: {query}")


@mcp.tool()
def search_quran(
    query: str,
    edition: str = "en.sahih",
    limit: int = 5,
    exact_search: bool = False,
) -> str:
    """Search Quran text by topic or keyword and return ayah references."""
    url = f"{API_BASE_URL}/search/{query}"
    params = {
        "editionIdentifier": edition,
        "exactSearch": str(exact_search).lower(),
        "limit": max(1, min(limit, 10)),
    }
    try:
        data = fetch_json(url, params=params)
        search_data = data.get("data", {})
        ayahs = search_data.get("ayahs", [])
        if not ayahs:
            return f"No Quran search results found for: {query}"

        lines = []
        for ayah in ayahs:
            surah_number = ayah["surah"]["number"]
            ayah_number = ayah["numberInSurah"]
            text = ayah["text"]
            lines.append(f"{surah_number}:{ayah_number} - {text}")

        return f"Search results for '{query}'\n\n" + "\n".join(lines)
    except Exception as exc:
        return f"Error searching Quran: {exc}"


@mcp.tool()
def get_ayah(reference: str, edition: str = "quran-uthmani") -> str:
    """Get a specific ayah by reference."""
    url = f"{API_BASE_URL}/ayah/{reference}"
    try:
        data = fetch_json(url, params={"edition": edition})
        ayah = data["data"]
        return (
            f"Ayah {ayah['surah']['number']}:{ayah['numberInSurah']} - "
            f"{ayah['text']}"
        )
    except Exception as exc:
        return f"Error fetching ayah: {exc}"


@mcp.tool()
def get_surah(surah_number: int, edition: str = "quran-uthmani") -> str:
    """Get a full surah by number."""
    try:
        data = fetch_json(f"{API_BASE_URL}/surah/{surah_number}/{edition}")
        surah = data["data"]
        verses = "\n".join(
            f"{ayah['numberInSurah']}: {ayah['text']}" for ayah in surah["ayahs"]
        )
        return f"Surah {surah['number']} - {surah['name']}\n\n{verses}"
    except Exception as exc:
        return f"Error fetching surah: {exc}"


@mcp.tool()
def show_surah(query: str, edition: str = "quran-uthmani") -> str:
    """Show a surah by number or name."""
    try:
        return get_surah(resolve_surah_query(query), edition=edition)
    except Exception as exc:
        return f"Error showing surah: {exc}"


@mcp.tool()
def list_surahs() -> str:
    """List all surah numbers with Arabic and English names."""
    try:
        lines = [
            f"{surah['number']}: {surah['englishName']} ({surah['name']})"
            for surah in get_surah_catalog()
        ]
        return "Surah List\n\n" + "\n".join(lines)
    except Exception as exc:
        return f"Error listing surahs: {exc}"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
