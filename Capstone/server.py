import os
import re
import unicodedata
from functools import lru_cache

from mcp.server.fastmcp import FastMCP
import httpx

API_BASE_URL = "https://api.qurani.ai/gw/qh/v1"

mcp = FastMCP(
    "Qurani.ai MCP Server",
    host=os.getenv("FASTMCP_HOST", "127.0.0.1"),
    port=int(os.getenv("FASTMCP_PORT", "8000")),
)


def fetch_json(url: str, params: dict | None = None, timeout: int = 10) -> dict:
    response = httpx.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    return response.json()


def fetch_surah_data(surah_number: int, edition: str) -> dict:
    url = f"{API_BASE_URL}/surah/{surah_number}/{edition}"
    data = fetch_json(url)
    return data["data"]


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
def get_surah_name_index() -> dict[str, int]:
    surahs = fetch_json(f"{API_BASE_URL}/quran/quran-simple", timeout=30)["data"]["surahs"]
    index: dict[str, int] = {}
    for surah in surahs:
        number = surah["number"]
        aliases = {
            str(number),
            surah["englishName"],
            surah["englishNameTranslation"],
            surah["name"],
            surah["name"].replace("سورة", "").strip(),
        }
        for alias in aliases:
            normalized = normalize_surah_name(alias)
            if normalized:
                index[normalized] = number
    return index


@lru_cache(maxsize=1)
def get_surah_catalog() -> list[dict]:
    return fetch_json(f"{API_BASE_URL}/quran/quran-simple", timeout=30)["data"]["surahs"]


@lru_cache(maxsize=1)
def get_surah_skeleton_index() -> dict[str, int]:
    index = get_surah_name_index()
    skeleton_index: dict[str, int] = {}
    for alias, number in index.items():
        skeleton = latin_surah_skeleton(alias)
        if skeleton:
            skeleton_index[skeleton] = number
    return skeleton_index


def resolve_surah_query(query: str) -> int:
    query = query.strip()
    if query.isdigit():
        number = int(query)
        if 1 <= number <= 114:
            return number
        raise ValueError("Surah number must be between 1 and 114")

    normalized_query = normalize_surah_name(query)
    index = get_surah_name_index()

    if normalized_query in index:
        return index[normalized_query]

    skeleton_query = latin_surah_skeleton(query)
    skeleton_index = get_surah_skeleton_index()
    if skeleton_query in skeleton_index:
        return skeleton_index[skeleton_query]

    partial_matches = [
        number for alias, number in index.items()
        if normalized_query and normalized_query in alias
    ]
    if len(partial_matches) == 1:
        return partial_matches[0]

    skeleton_partial_matches = [
        number for alias, number in skeleton_index.items()
        if skeleton_query and skeleton_query in alias
    ]
    if len(skeleton_partial_matches) == 1:
        return skeleton_partial_matches[0]

    raise ValueError(f"Could not resolve surah name or number: {query}")


@mcp.tool()
def list_surahs() -> str:
    """List all surah numbers with Arabic and English names."""
    try:
        surahs = get_surah_catalog()
        lines = [
            f"{surah['number']}: {surah['englishName']} ({surah['name']})"
            for surah in surahs
        ]
        return "Surah List\n\n" + "\n".join(lines)
    except Exception as e:
        return f"Error listing surahs: {str(e)}"


@mcp.tool()
def search_surah_names(query: str, limit: int = 10) -> str:
    """Search surahs by partial Arabic or English name."""
    try:
        normalized_query = normalize_surah_name(query)
        skeleton_query = latin_surah_skeleton(query)

        matches = []
        for surah in get_surah_catalog():
            english_name = surah["englishName"]
            english_translation = surah["englishNameTranslation"]
            arabic_name = surah["name"]

            candidates = {
                normalize_surah_name(english_name),
                normalize_surah_name(english_translation),
                normalize_surah_name(arabic_name),
                normalize_surah_name(arabic_name.replace("سورة", "").strip()),
            }
            best_score = None
            for candidate in candidates:
                if not candidate:
                    continue

                if normalized_query:
                    if candidate == normalized_query:
                        score = (0, len(candidate), surah["number"])
                    elif candidate.startswith(normalized_query):
                        score = (1, len(candidate) - len(normalized_query), surah["number"])
                    elif f" {normalized_query}" in candidate or normalized_query in candidate:
                        score = (2, candidate.find(normalized_query), len(candidate), surah["number"])
                    else:
                        score = None

                    if score is not None and (best_score is None or score < best_score):
                        best_score = score

                skeleton_candidate = latin_surah_skeleton(candidate)
                if skeleton_query and skeleton_candidate:
                    if skeleton_candidate == skeleton_query:
                        score = (3, len(skeleton_candidate), surah["number"])
                    elif skeleton_candidate.startswith(skeleton_query):
                        score = (4, len(skeleton_candidate) - len(skeleton_query), surah["number"])
                    elif skeleton_query in skeleton_candidate:
                        score = (
                            5,
                            skeleton_candidate.find(skeleton_query),
                            len(skeleton_candidate),
                            surah["number"],
                        )
                    else:
                        score = None

                    if score is not None and (best_score is None or score < best_score):
                        best_score = score

            if best_score is not None:
                matches.append((best_score, surah))

        if not matches:
            return f"No surahs found matching: {query}"

        matches.sort(key=lambda item: item[0])
        lines = [
            f"{surah['number']}: {surah['englishName']} ({surah['name']})"
            for _, surah in matches[:max(1, limit)]
        ]
        return "Surah Search Results\n\n" + "\n".join(lines)
    except Exception as e:
        return f"Error searching surah names: {str(e)}"


@mcp.tool()
def get_ayah(reference: str, edition: str = "quran-uthmani") -> str:
    """Get a specific ayah by reference and edition.

    Args:
        reference: Ayah reference like '2:255'
        edition: Edition identifier, default 'quran-uthmani'
    """
    url = f"{API_BASE_URL}/ayah/{reference}"
    params = {"edition": edition}
    try:
        data = fetch_json(url, params=params)
        # Format the response nicely
        if "data" in data:
            ayah_data = data["data"]
            surah_num = ayah_data.get('surah', {}).get('number', '')
            ayah_num = ayah_data.get('numberInSurah', '')
            text = ayah_data.get('text', '')
            return f"Ayah {surah_num}:{ayah_num} - {text}"
        return str(data)
    except Exception as e:
        return f"Error fetching ayah: {str(e)}"


@mcp.tool()
def get_surah(surah_number: int, edition: str = "quran-uthmani") -> str:
    """Get a complete surah by number and edition.

    Args:
        surah_number: Surah number (1-114)
        edition: Edition identifier, default 'quran-uthmani'
    """
    try:
        surah_data = fetch_surah_data(surah_number, edition)
        ayahs = surah_data.get("ayahs", [])
        verses = "\n".join([
            f"{ayah['numberInSurah']}: {ayah['text']}"
            for ayah in ayahs
        ])
        surah_num = surah_data.get('number', '')
        name = surah_data.get('name', '')
        return f"Surah {surah_num} - {name}\n\n{verses}"
    except Exception as e:
        return f"Error fetching surah: {str(e)}"


@mcp.tool()
def get_surah_multilingual(
    surah_number: int,
    arabic_edition: str = "quran-simple",
    english_edition: str = "en.sahih",
    urdu_edition: str = "ur.jalandhry",
) -> str:
    """Get a surah with Arabic, English, and Urdu text side by side.

    Args:
        surah_number: Surah number (1-114)
        arabic_edition: Arabic text edition. Defaults to quran-simple because
            it is typically easier for Urdu readers than Uthmani text.
        english_edition: English translation edition.
        urdu_edition: Urdu translation edition.
    """
    try:
        arabic_data = fetch_surah_data(surah_number, arabic_edition)
        english_data = fetch_surah_data(surah_number, english_edition)
        urdu_data = fetch_surah_data(surah_number, urdu_edition)

        arabic_ayahs = arabic_data.get("ayahs", [])
        english_ayahs = english_data.get("ayahs", [])
        urdu_ayahs = urdu_data.get("ayahs", [])

        if not (len(arabic_ayahs) == len(english_ayahs) == len(urdu_ayahs)):
            return "Error fetching multilingual surah: edition ayah counts do not match"

        verses = []
        for arabic_ayah, english_ayah, urdu_ayah in zip(arabic_ayahs, english_ayahs, urdu_ayahs):
            verse_number = arabic_ayah["numberInSurah"]
            verses.append(
                f"{verse_number}:\n"
                f"AR: {arabic_ayah['text']}\n"
                f"EN: {english_ayah['text']}\n"
                f"UR: {urdu_ayah['text']}"
            )

        surah_num = arabic_data.get("number", "")
        arabic_name = arabic_data.get("name", "")
        english_name = arabic_data.get("englishName", "")
        return (
            f"Surah {surah_num} - {english_name} ({arabic_name})\n"
            f"Arabic edition: {arabic_edition}\n"
            f"English edition: {english_edition}\n"
            f"Urdu edition: {urdu_edition}\n\n"
            + "\n\n".join(verses)
        )
    except Exception as e:
        return f"Error fetching multilingual surah: {str(e)}"


@mcp.tool()
def show_surah(
    query: str,
    multilingual: bool = False,
    edition: str = "quran-uthmani",
    arabic_edition: str = "quran-simple",
    english_edition: str = "en.sahih",
    urdu_edition: str = "ur.jalandhry",
) -> str:
    """Show a surah by number or name.

    Args:
        query: Surah number or name, e.g. '55', 'rahman', 'ar-rahman', or 'الرحمن'
        multilingual: If true, return Arabic, English, and Urdu together.
        edition: Edition to use for single-language mode.
        arabic_edition: Arabic edition for multilingual mode.
        english_edition: English edition for multilingual mode.
        urdu_edition: Urdu edition for multilingual mode.
    """
    try:
        surah_number = resolve_surah_query(query)
        if multilingual:
            return get_surah_multilingual(
                surah_number=surah_number,
                arabic_edition=arabic_edition,
                english_edition=english_edition,
                urdu_edition=urdu_edition,
            )
        return get_surah(surah_number=surah_number, edition=edition)
    except Exception as e:
        return f"Error showing surah: {str(e)}"


@mcp.tool()
def get_complete_quran(edition: str = "quran-uthmani") -> str:
    """Get the complete Quran in the specified edition.

    Args:
        edition: Edition identifier, default 'quran-uthmani'
    """
    url = f"{API_BASE_URL}/quran"
    params = {"edition": edition}
    try:
        data = fetch_json(url, params=params, timeout=30)
        # Format the response - this will be large, so summarize
        if "data" in data:
            surahs = data["data"]["surahs"]
            total_surahs = len(surahs)
            total_ayahs = sum(len(s["ayahs"]) for s in surahs)
            return (f"Complete Quran in {edition}: {total_surahs} surahs, "
                    f"{total_ayahs} ayahs. Full text too large to display.")
        return str(data)
    except Exception as e:
        return f"Error fetching complete Quran: {str(e)}"


@mcp.tool()
def get_random_ayah(edition: str = "quran-uthmani") -> str:
    """Get a random ayah from the Quran.

    Args:
        edition: Edition identifier, default 'quran-uthmani'
    """
    url = f"{API_BASE_URL}/ayah/random"
    params = {"edition": edition}
    try:
        data = fetch_json(url, params=params)
        if "data" in data:
            ayah_data = data["data"]
            surah_num = ayah_data.get('surah', {}).get('number', '')
            ayah_num = ayah_data.get('numberInSurah', '')
            text = ayah_data.get('text', '')
            return f"Random Ayah {surah_num}:{ayah_num} - {text}"
        return str(data)
    except Exception as e:
        return f"Error fetching random ayah: {str(e)}"


@mcp.tool()
def get_juz(juz_number: int, edition: str = "quran-uthmani") -> str:
    """Get a complete Juz (part) by number.

    Args:
        juz_number: Juz number (1-30)
        edition: Edition identifier, default 'quran-uthmani'
    """
    url = f"{API_BASE_URL}/juz/{juz_number}"
    params = {"edition": edition}
    try:
        data = fetch_json(url, params=params)
        if "data" in data:
            juz_data = data["data"]
            ayahs = juz_data.get("ayahs", [])
            verses = "\n".join([
                (f"{ayah['surah']['number']}:{ayah['numberInSurah']}: "
                 f"{ayah['text']}")
                for ayah in ayahs[:20]  # Limit to first 20 for brevity
            ])
            if len(ayahs) > 20:
                verses += f"\n... and {len(ayahs) - 20} more ayahs"
            return f"Juz {juz_number}\n\n{verses}"
        return str(data)
    except Exception as e:
        return f"Error fetching juz: {str(e)}"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
