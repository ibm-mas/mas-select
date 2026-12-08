#!/usr/bin/env python3
"""Watch IBM Maximo Manage topics that the Select help center is based on.

Two modes:

  check   (used by the weekly GitHub Action)
          Fetches every watched topic, compares a hash of its normalized text
          with scripts/manage_watch_state.json, and writes a short report that
          lists changed, new and removed topics by title and URL only.
          The repo is public, so nothing from IBM's text is stored or printed.

  diff    (run locally)
          Fetches the topics again and diffs the full text against private
          snapshots in project-docs/sources/maximo-manage/watch/ (gitignored).
          Writes a detailed report with a decision table to
          project-docs/sources/maximo-manage/reports/ (gitignored).
          Add --accept to save the new text as the next baseline.

Only the Python standard library is used. Pages are fetched through
r.jina.ai because direct requests to ibm.com/docs return 403.
"""

import argparse
import datetime
import difflib
import hashlib
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WATCHLIST = ROOT / "scripts" / "manage_watchlist.json"
STATE = ROOT / "scripts" / "manage_watch_state.json"
SOURCES = ROOT / "project-docs" / "sources" / "maximo-manage"
SNAPSHOTS = SOURCES / "watch"
REPORTS = SOURCES / "reports"
APPLIED = SOURCES / "applied-changes.md"
SCOPE = SOURCES / "scope.json"
APP_LIST = ROOT / "_context" / "select-applications.md"
CHECK_REPORT = ROOT / "manage-watch-report.md"

BASE = "https://www.ibm.com/docs/en/maximo-manage/cd?topic="
PROXY = "https://r.jina.ai/"
DELAY_SECONDS = 3.5  # the free proxy allows about 20 requests a minute
TOC_LINK = re.compile(
    r"\*\s+\[([^\]]+)\]\(https://www\.ibm\.com/docs/en/maximo-manage/cd\?topic=([^)&#\s]+)[^)]*\)"
)


# ---------------------------------------------------------------- fetching


def fetch(slug):
    """Return the proxy's markdown for a topic, or raise RuntimeError."""
    req = urllib.request.Request(
        PROXY + BASE + slug, headers={"User-Agent": "mas-select-manage-watch"}
    )
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                text = resp.read().decode("utf-8", errors="replace")
            if "Markdown Content:" in text and "URL Source:" in text:
                return text
            last_error = "response was not an IBM Docs topic"
        except Exception as exc:  # network errors are retried
            last_error = str(exc)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(last_error)


def parse_toc(raw):
    """Return [(indent, title, slug)] from the table of contents in a page."""
    entries = []
    for line in raw.splitlines():
        match = TOC_LINK.search(line)
        if match:
            entries.append((match.start(), match.group(1).strip(), match.group(2)))
    return entries


def descendants(entries, slug):
    """Return [(title, slug)] for every topic under slug in the contents."""
    for i, (indent, _title, entry_slug) in enumerate(entries):
        if entry_slug == slug:
            found = []
            for child_indent, child_title, child_slug in entries[i + 1:]:
                if child_indent <= indent:
                    break
                found.append((child_title, child_slug))
            return found
    return []


AI_NOISE = (
    "AI",
    "Portions of this content were created with the assistance of AI technology.",
    "For more information, view the AI model documentation.",
)


def normalize(raw):
    """Return (title, last_updated, body) with page chrome, links and noise removed."""
    lines = raw.splitlines()
    title = ""
    for line in lines[:3]:
        if line.startswith("Title:"):
            title = line[6:].split("|")[0].strip()
    # The topic body starts after the heading that is followed by "Last Updated",
    # or directly after "Markdown Content:" on pages without page chrome.
    start = None
    for i, line in enumerate(lines):
        if line.startswith("# ") and any(
            l.startswith("Last Updated:") for l in lines[i + 1:i + 4]
        ):
            start = i + 1
            title = line[2:].strip() or title
    if start is None:
        if any(l.strip() == "Focus sentinel" for l in lines):
            raise RuntimeError("no topic heading found")
        start = next(i for i, l in enumerate(lines) if l.startswith("Markdown Content:")) + 1
    body_lines = []
    last_updated = ""
    for line in lines[start:]:
        if line.startswith("While IBM values") or line.startswith("**Parent topic"):
            break
        if line.startswith("Last Updated:"):
            last_updated = line.split(":", 1)[1].strip()
            continue
        line = line.replace("\xa0", " ").replace("\u2122", "").replace("\u00ae", "")
        line = re.sub(r"\[\]\(\S+?(?:\s+\"[^\"]*\")?\)", "", line)  # empty anchor links
        line = re.sub(r"\[([^\]]*)\]\(\S+?(?:\s+\"[^\"]*\")?\)", r"\1", line)  # keep link text
        line = re.sub(r"^#+\s*", "", line)
        line = line.replace("**", "")
        line = re.sub(r"\s+", " ", line).strip()
        if (
            not line
            or line == "Copy to clipboard"
            or line in AI_NOISE
            or line.startswith("View disclaimer")
            or "created with the assistance of AI technology" in line
            or "view the AI model documentation" in line
        ):
            continue
        body_lines.append(line)
    body = "\n".join(body_lines)
    if len(body) < 80:
        raise RuntimeError("topic body is too short to be real")
    return title or "Untitled", last_updated, body


def digest(body):
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


# ------------------------------------------------------------------ watchlist


def load_watchlist():
    data = json.loads(WATCHLIST.read_text(encoding="utf-8"))
    return data["roots"]


def resolve_topics(roots):
    """Expand the watchlist to {slug: {title, select_pages, root}} plus errors."""
    topics, errors = {}, []
    for root in roots:
        slug = root["slug"]
        try:
            raw = fetch(slug)
        except RuntimeError as exc:
            errors.append((slug, str(exc)))
            time.sleep(DELAY_SECONDS)
            continue
        time.sleep(DELAY_SECONDS)
        title, _, _ = normalize(raw)
        topics.setdefault(
            slug, {"title": title, "select_pages": root.get("select_pages", []), "root": slug}
        )
        if root.get("children"):
            for child_title, child_slug in descendants(parse_toc(raw), slug):
                topics.setdefault(
                    child_slug,
                    {"title": child_title, "select_pages": root.get("select_pages", []), "root": slug},
                )
    return topics, errors


def fetch_all(topics):
    """Return ({slug: (title, last_updated, body)}, [(slug, error)])."""
    results, errors = {}, []
    for slug in topics:
        try:
            results[slug] = normalize(fetch(slug))
        except RuntimeError as exc:
            errors.append((slug, str(exc)))
        time.sleep(DELAY_SECONDS)
    return results, errors


def topic_url(slug):
    return BASE + slug


# ---------------------------------------------------------------------- check


def run_check():
    roots = load_watchlist()
    topics, errors = resolve_topics(roots)
    if not topics:
        print("No topics could be resolved. State left unchanged.", file=sys.stderr)
        return 1
    results, fetch_errors = fetch_all(topics)
    errors += fetch_errors
    if len(errors) > max(3, len(topics) // 4):
        print(f"Too many fetch failures ({len(errors)}). State left unchanged.", file=sys.stderr)
        return 1

    old = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else None
    old_topics = (old or {}).get("topics", {})
    new_topics, changed, added = {}, [], []
    for slug, (title, last_updated, body) in results.items():
        new_topics[slug] = {"title": title, "last_updated": last_updated, "hash": digest(body)}
        if old is not None:
            if slug not in old_topics:
                added.append(slug)
            elif old_topics[slug]["hash"] != new_topics[slug]["hash"]:
                changed.append(slug)
    for slug, _err in errors:  # keep the old entry when a fetch failed
        if slug in old_topics:
            new_topics[slug] = old_topics[slug]
    removed = [
        slug for slug in old_topics
        if slug not in new_topics and slug not in {s for s, _ in errors}
    ]

    state = {
        "checked": datetime.date.today().isoformat(),
        "topics": dict(sorted(new_topics.items())),
    }
    if old is None or old_topics != state["topics"]:  # no weekly commit when nothing changed
        STATE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    lines = [f"# Maximo Manage changes found on {state['checked']}", ""]
    if old is None:
        lines += [f"Baseline created for {len(new_topics)} topics. Nothing to review yet.", ""]
    elif not (changed or added or removed):
        lines += ["No changes in the watched topics.", ""]
    else:
        lines += [
            "Topics whose text changed, topics that are new in the contents, and "
            "topics that left it. Run `python3 scripts/manage_watch.py diff` locally "
            "to see the text changes and to prepare the decision table.",
            "",
        ]
        for heading, slugs in (("Changed", changed), ("New", added), ("Removed", removed)):
            if slugs:
                lines.append(f"## {heading}")
                lines.append("")
                for slug in slugs:
                    entry = new_topics.get(slug) or old_topics[slug]
                    pages = topics.get(slug, {}).get("select_pages") or []
                    mapped = ", ".join(f"`{p}`" for p in pages) or "no Select page mapped"
                    lines.append(f"- [{entry['title']}]({topic_url(slug)}) ({mapped})")
                lines.append("")
    if errors:
        lines += ["## Could not fetch", ""]
        lines += [f"- `{slug}`: {err}" for slug, err in errors]
        lines.append("")
    CHECK_REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"::notice::changed={len(changed)} new={len(added)} removed={len(removed)}")
    return 0


# ----------------------------------------------------------------------- diff


def snapshot_path(slug):
    return SNAPSHOTS / f"{slug}.txt"


def legacy_body(slug):
    """Find an older saved copy of a topic and return its normalized body."""
    needle = "URL Source: " + BASE + slug
    for path in SOURCES.glob("*.md"):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if needle in text.splitlines()[:6]:
            try:
                return normalize(text)[2]
            except RuntimeError:
                return None
    return None


def sentences(body):
    out = []
    for line in body.splitlines():
        parts = re.split(r"(?<=[.!?])\s+", line)
        out.extend(p for p in parts if p)
    return out


def classify(old_body, new_body):
    strip = lambda s: re.sub(r"[\W\d_]+", "", s.lower())
    if strip(old_body) == strip(new_body):
        return "Cosmetic"
    ratio = difflib.SequenceMatcher(None, old_body.split(), new_body.split(), autojunk=False).ratio()
    return "Small wording change" if ratio >= 0.97 else "Review"


def not_in_select_terms():
    """Names from the NOT in Select table of the private application list."""
    if not APP_LIST.exists():
        return []
    terms, active = [], False
    for line in APP_LIST.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            active = line.startswith("## NOT in Select")
            continue
        if active and line.startswith("|"):
            name = line.split("|")[1].strip()
            if name and name != "Name" and not set(name) <= set("-: "):
                terms.append(name)
    return terms


def load_scope():
    """Load the private scope file: which topics and terms are outside Select."""
    data = {"topics": {}, "roots": {}, "extra_terms": [], "skip_list_terms": []}
    if SCOPE.exists():
        data.update(json.loads(SCOPE.read_text(encoding="utf-8")))
    list_terms = [t for t in not_in_select_terms() if t not in data["skip_list_terms"]]
    rx = [(t, re.compile(r"\b" + re.escape(t) + r"\b")) for t in list_terms]
    rx += [(t, re.compile(r"\b" + re.escape(t) + r"\b", re.I)) for t in data["extra_terms"]]
    data["rx"] = rx
    return data


def topic_scope(scope, slug, root):
    """Return (status, reason). Status is in, out or unknown."""
    entry = scope["topics"].get(slug) or scope["roots"].get(root)
    if entry:
        return entry["scope"], entry.get("reason", "")
    return "unknown", ""


def split_by_terms(diff_lines, scope):
    """Split changed lines into (kept, [(line, term)]) using the out of scope terms."""
    kept, dropped = [], []
    for line in diff_lines:
        term = next((t for t, rx in scope["rx"] if rx.search(line[1:])), None)
        if term:
            dropped.append((line, term))
        else:
            kept.append(line)
    return kept, dropped


def run_diff(accept):
    roots = load_watchlist()
    topics, errors = resolve_topics(roots)
    results, fetch_errors = fetch_all(topics)
    errors += fetch_errors
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)

    state_existed = STATE.exists()
    old_state = json.loads(STATE.read_text(encoding="utf-8")) if state_existed else {"topics": {}}
    changed, new_topics, same, baseline = [], [], 0, 0
    for slug, (title, last_updated, body) in results.items():
        path = snapshot_path(slug)
        if path.exists():
            old_body = path.read_text(encoding="utf-8")
        else:
            old_body = legacy_body(slug)
        if old_body is None:
            if state_existed and slug not in old_state["topics"]:
                new_topics.append((slug, title, body))
            else:
                baseline += 1
        elif old_body != body:
            changed.append((slug, title, old_body, body, classify(old_body, body)))
        else:
            same += 1
        if accept:
            path.write_text(body, encoding="utf-8")

    state = old_state
    gone = [s for s in state["topics"] if s not in results and s not in {e[0] for e in errors}]
    if accept:
        merged = {s: e for s, e in state["topics"].items() if s in {x[0] for x in errors}}
        for slug, (title, last_updated, body) in results.items():
            merged[slug] = {"title": title, "last_updated": last_updated, "hash": digest(body)}
        STATE.write_text(
            json.dumps({"checked": datetime.date.today().isoformat(), "topics": dict(sorted(merged.items()))}, indent=2) + "\n",
            encoding="utf-8",
        )

    scope = load_scope()
    needs, disregarded, cosmetic = [], [], []
    for slug, title, old_body, new_body, kind in changed:
        if kind == "Cosmetic":
            cosmetic.append(title)
            continue
        status, reason = topic_scope(scope, slug, topics[slug]["root"])
        if status == "out":
            disregarded.append((title, "Whole topic", reason))
            continue
        diff = [d for d in difflib.unified_diff(sentences(old_body), sentences(new_body), lineterm="", n=0)
                if not d.startswith(("---", "+++", "@@"))]
        if not diff:
            cosmetic.append(title)
            continue
        kept, dropped = split_by_terms(diff, scope)
        if not kept:
            terms = ", ".join(sorted({t for _l, t in dropped}))
            disregarded.append((title, "Changed sentences", f"Every changed sentence names: {terms}"))
            continue
        needs.append({"slug": slug, "title": title, "kind": kind, "status": status, "kept": kept, "dropped": dropped})
    for slug, title, body in new_topics:
        status, reason = topic_scope(scope, slug, topics[slug]["root"])
        if status == "out":
            disregarded.append((title, "Whole topic (new)", reason))
        else:
            needs.append({"slug": slug, "title": title, "kind": "New topic", "status": status,
                          "kept": None, "dropped": [], "words": len(body.split())})

    today = datetime.date.today().isoformat()
    out = [f"# Maximo Manage change report, {today}", "",
           "Private. Never copy this text into `docs/`.", ""]

    out += ["## 1. Changes made without your input", ""]
    if APPLIED.exists():
        log = APPLIED.read_text(encoding="utf-8").splitlines()
        rows = [l for l in log if l.startswith("|")]
        out += ["### Table 1: Changes applied because they were clearly needed", ""]
        out += rows if len(rows) > 2 else ["_None recorded yet._"]
    else:
        out += ["_None recorded yet._"]
    out.append("")

    out += ["## 2. Changes that need your decision", ""]
    if not needs and not gone:
        out += ["No changes need a decision.", ""]
    else:
        out += ["### Table 2: Manage topics to review", "",
                "| Manage topic | What changed | Scope | Select page | Suggested action | Decision |",
                "|---|---|---|---|---|---|"]
        for n in needs:
            pages = topics[n["slug"]]["select_pages"]
            mapped = "<br>".join(pages) or "none mapped"
            if n["status"] == "unknown":
                action = "Decide whether this is in Select"
            elif pages:
                action = "Compare with the page"
            else:
                action = "Decide whether Select needs a page"
            label = "In Select" if n["status"] == "in" else "Not decided"
            out.append(f"| [{n['title']}]({topic_url(n['slug'])}) | {n['kind']} | {label} | {mapped} | {action} | Include / Skip / Ask SME |")
        for slug in gone:
            entry = state["topics"][slug]
            out.append(f"| {entry['title']} | Left the contents | Not decided | none | Check the Select page that used it | Include / Skip / Ask SME |")
        out.append("")

    out += ["## 3. Disregarded because Select does not include them", ""]
    if disregarded:
        out += ["### Table 3: Changes left out of Table 2", "",
                "| Manage topic | Level | Reason |", "|---|---|---|"]
        out += [f"| {t} | {lvl} | {why} |" for t, lvl, why in disregarded]
    else:
        out.append("Nothing was disregarded.")
    out.append("")
    if cosmetic:
        out += ["Cosmetic changes ignored: " + ", ".join(cosmetic) + ".", ""]

    undecided = [(slug, t["title"]) for slug, t in topics.items()
                 if topic_scope(scope, slug, t["root"])[0] == "unknown"]
    if undecided:
        out += ["## 4. Watched topics with no scope decision", "",
                "Changes to these topics always appear in Table 2. Add each one to `scope.json` as in or out when you know.", "",
                "### Table 4: Topics without a scope decision", "", "| Manage topic |", "|---|"]
        out += [f"| [{t}]({topic_url(s)}) |" for s, t in undecided]
        out.append("")

    out += ["## 5. Text changes", ""]
    for n in needs:
        out += [f"### {n['title']}", "", f"Source: {topic_url(n['slug'])}", ""]
        if n["kept"] is None:
            out += [f"New topic, {n['words']} words. Open the source to read it.", ""]
            continue
        out += ["```diff"] + n["kept"] + ["```", ""]
        if n["dropped"]:
            terms = ", ".join(sorted({t for _l, t in n["dropped"]}))
            count = len(n["dropped"])
            out += [f"{count} changed {'sentence was' if count == 1 else 'sentences were'} left out because {'it names' if count == 1 else 'they name'}: {terms}.", ""]
    if errors:
        out += ["## Could not fetch", ""]
        out += [f"- `{slug}`: {err}" for slug, err in errors]
        out.append("")

    report = REPORTS / f"{today}.md"
    report.write_text("\n".join(out), encoding="utf-8")
    print(f"Topics checked: {len(results)}. Unchanged: {same}. Changed: {len(changed)} "
          f"(cosmetic {len(cosmetic)}). New: {len(new_topics)}. Baseline only: {baseline}. Removed: {len(gone)}. "
          f"Fetch errors: {len(errors)}.")
    print(f"Needs a decision: {len(needs)}. Disregarded: {len(disregarded)}. Scope undecided: {len(undecided)}.")
    print(f"Report: {report}")
    print("Snapshots updated." if accept else "Snapshots not updated. Re-run with --accept after review.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mode", choices=["check", "diff"])
    parser.add_argument("--accept", action="store_true", help="diff mode: save the new text as the baseline")
    args = parser.parse_args()
    return run_check() if args.mode == "check" else run_diff(args.accept)


if __name__ == "__main__":
    sys.exit(main())
