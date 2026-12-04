"""Build a synonym map for search from the tooltip definitions.

Each tooltip in docs/.snippets ends with "You might know this as: a, b, or c".
Those words are not in the page text, so the search index cannot match them.
This hook reads the same snippet files and exposes a map of
synonym -> [terms] as config.extra["search_synonyms"]. The search page
(tools/overrides/search.html) uses it to add the MAS Select term to a query that
contains a synonym, for example "standard jobs" also searches "job plans".

docs/.snippets is the default; docs/.snippets.<lang> overrides it per language.
"""

import re
from pathlib import Path

_ENTRY = re.compile(
    r"^\*\[(?P<term>[^\]]+)\]:.*<strong>You might know this as:</strong>\s*(?P<list>.+)$"
)
_SPLIT = re.compile(r",\s*(?:or\s+)?|\s+or\s+")
_PAREN = re.compile(r"\(([^)]*)\)")

# Synonyms too generic to expand: they would add the term to unrelated searches.
SKIP = {
    "area", "areas", "equipment", "incident", "incidents", "job", "jobs",
    "machine", "machines", "request", "requests", "role", "roles",
    "stock", "stores", "team", "teams", "trigger", "triggers", "unit", "units",
    "warehouse", "counter", "counters",
}


def _split(text):
    """Split 'a, b, or c (X)' into ['a', 'b', 'c', 'x']."""
    items = []
    for part in _SPLIT.split(text.strip()):
        part = part.strip().rstrip(".").lower()
        if not part:
            continue
        for inner in _PAREN.findall(part):
            if inner.strip():
                items.append(inner.strip())
        part = _PAREN.sub("", part).strip()
        if part:
            items.append(part)
    return items


def _parse(path):
    entries = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = _ENTRY.match(line)
        if m:
            entries.setdefault(m.group("term").lower(), set()).update(_split(m.group("list")))

    terms = set(entries)
    synonyms = {}
    for term, items in entries.items():
        for syn in items:
            # A synonym that is itself a defined term already has its own pages.
            if syn in SKIP or syn in terms or syn == term:
                continue
            synonyms.setdefault(syn, set()).add(term)
    return {syn: sorted(found) for syn, found in sorted(synonyms.items())}


CUSTOM_SYNONYMS = {
    "default": {
        "no records": ["why can't i see records", "list tab", "press enter", "clear filter"],
        "no record": ["why can't i see records", "list tab", "press enter", "clear filter"],
        "empty list": ["why can't i see records", "list tab", "press enter", "clear filter"],
        "blank list": ["why can't i see records", "list tab", "press enter", "clear filter"],
        "where are my records": ["why can't i see records", "list tab", "press enter", "clear filter"],
        "records disappeared": ["why can't i see records", "list tab", "clear filter"],
        "records missing": ["why can't i see records", "list tab", "clear filter"],
    },
    "fr": {
        "aucun enregistrement": ["pourquoi les enregistrements ne s'affichent pas", "onglet liste", "appuyer sur entrée", "effacer le filtre"],
        "liste vide": ["pourquoi les enregistrements ne s'affichent pas", "onglet liste", "appuyer sur entrée", "effacer le filtre"],
    }
}


def on_config(config):
    docs = Path(config["docs_dir"])
    maps = {}
    for path in sorted(docs.glob(".snippets*")):
        locale = path.name[len(".snippets"):].lstrip(".") or "default"
        parsed = _parse(path)
        if locale in CUSTOM_SYNONYMS:
            parsed.update(CUSTOM_SYNONYMS[locale])
        maps[locale] = parsed
    if "default" not in maps and "default" in CUSTOM_SYNONYMS:
        maps["default"] = CUSTOM_SYNONYMS["default"].copy()
    config["extra"]["search_synonyms"] = maps
    return config
