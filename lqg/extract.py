"""Pull JSON objects and code blocks out of raw model text. Pure functions."""
import json
import re

THINK_RE = re.compile(r"<think>.*?</think>", re.S | re.I)
FENCE_RE = re.compile(r"^[ \t]*```[ \t]*([A-Za-z0-9_+#.-]*)[^\n]*\n(.*?)^[ \t]*```[ \t]*$", re.S | re.M)


def strip_reasoning(text: str) -> str:
    """Remove inline <think> blocks (and a dangling unterminated one at the start)."""
    text = THINK_RE.sub("", text or "")
    if "</think>" in text:  # opening tag eaten by the server, closing tag kept
        text = text.split("</think>")[-1]
    if text.lstrip().lower().startswith("<think>"):  # never closed: cut off while still reasoning
        return ""
    return text.strip()


def fenced_blocks(text: str) -> list[tuple[str, str]]:
    """Return [(lang_lowercase, body)] for every fenced block, in order."""
    return [(m.group(1).lower(), m.group(2)) for m in FENCE_RE.finditer(text)]


def _balanced_objects(text: str):
    """Yield every top-level balanced {...} substring (string-aware)."""
    depth, start, in_str, esc = 0, None, False, False
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"' and depth > 0:
            in_str = True
        elif ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth > 0:
            depth -= 1
            if depth == 0:
                yield text[start:i + 1]


def extract_json(text: str):
    """Find the answer JSON object.

    Returns (obj_or_None, how) where how is one of
    'strict' (whole reply is one JSON object), 'fenced', 'embedded', 'none'.
    Preference: whole text > last parsable fenced block > last parsable {...}.
    """
    text = strip_reasoning(text)
    try:
        obj = json.loads(text)
        if isinstance(obj, dict):
            return obj, "strict"
    except (json.JSONDecodeError, ValueError):
        pass
    for lang, body in reversed(fenced_blocks(text)):
        if lang in ("", "json", "jsonc", "json5"):
            try:
                obj = json.loads(body)
                if isinstance(obj, dict):
                    return obj, "fenced"
            except (json.JSONDecodeError, ValueError):
                continue
    for cand in reversed(list(_balanced_objects(text))):
        try:
            obj = json.loads(cand)
            if isinstance(obj, dict):
                return obj, "embedded"
        except (json.JSONDecodeError, ValueError):
            continue
    return None, "none"


LANG_ALIASES = {
    "python": {"python", "py", "python3"},
    "ts": {"ts", "typescript", "tsx"},
    "js": {"js", "javascript", "mjs", "node"},
    "cpp": {"cpp", "c++", "cc", "cxx", "hpp", "h", "arduino", "ino"},
    "sql": {"sql", "sqlite", "sqlite3"},
}


def extract_code(text: str, lang: str, must_contain: list[str]) -> str | None:
    """Pick the answer code block.

    Rule: among fenced blocks whose language tag matches `lang` (or untagged),
    take the LAST one containing every string in `must_contain`. If none
    contains them all, fall back to concatenating every matching-language
    block (models sometimes split declarations and implementation).
    """
    text = strip_reasoning(text)
    ok = LANG_ALIASES[lang]
    blocks = [b for (l, b) in fenced_blocks(text) if l in ok or l == ""]
    for body in reversed(blocks):
        if all(s in body for s in must_contain):
            return body
    joined = "\n\n".join(b for (l, b) in fenced_blocks(text) if l in ok)
    if joined and all(s in joined for s in must_contain):
        return joined
    return None
