"""Convert bullets.md (the bullet bank) into LaTeX macros.

Also merges private/bullets.md (git-ignored, same format) when it exists, so local builds
can use private entries; CI never has it.

Output: src/generated/bank.tex, defining for every entry  \\E@<entry-id>  (its heading)
and for every bullet  \\B@<bullet-id>  (its text). Resumes use \\Item{entry}{b1, b2}.

Usage: python tools/build_bank.py [--check]
  --check  parse and validate only, write nothing.
Exit code 1 on any format error or duplicate ID.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "bullets.md"
PRIVATE = ROOT / "private" / "bullets.md"
OUT = ROOT / "src" / "generated" / "bank.tex"

ENTRY_RE = re.compile(r"^### `([a-z0-9-]+)` (.+)$")
BULLET_RE = re.compile(r"^- `([a-z0-9-]+)` \[([a-z,]+)\] (.+)$")
META_RE = re.compile(r"^> ([a-z]+): (.*)$")
KNOWN_TAGS = {"ml", "sde", "sec", "iiitv", "master", "hold"}
NOTE_KEYS = {"source", "todo", "note"}

# Order matters: backslash first, then the rest.
ESCAPES = [
    ("\\", r"\textbackslash{}"),
    ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
    ("{", r"\{"), ("}", r"\}"), ("^", r"\^{}"),
]
SYMBOLS = {
    "~": r"$\sim$", "<": r"$<$", ">": r"$>$", "→": r"$\rightarrow$",
    "×": r"$\times$", "ε": r"$\varepsilon$", "≥": r"$\geq$", "≤": r"$\leq$",
}


def tex(text: str) -> str:
    """Escape plain text for LaTeX; **x** becomes \\textbf{x}."""
    parts = text.split("**")
    if len(parts) % 2 == 0:
        raise ValueError(f"unbalanced ** in: {text}")
    out = []
    for i, part in enumerate(parts):
        for a, b in ESCAPES:
            part = part.replace(a, b)
        part = "".join(SYMBOLS.get(ch, ch) for ch in part)
        out.append(rf"\textbf{{{part}}}" if i % 2 else part)
    return "".join(out)


def parse(lines: list[str]):
    entries, bullets, errors = {}, {}, []
    current = None
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if m := ENTRY_RE.match(line):
            eid, title = m.groups()
            if eid in entries:
                errors.append(f"line {n}: duplicate entry id {eid}")
            current = entries[eid] = {"title": title, "meta": {}, "bullets": []}
            continue
        if current is None:
            continue  # preamble / format notes
        if line.startswith("## ") or line == "---":
            current = None
            continue
        if line.startswith("> "):
            m = META_RE.match(line)
            if not m:
                errors.append(f"line {n}: bad metadata line: {line}")
                continue
            key, value = m.groups()
            if key in NOTE_KEYS:
                continue
            for pair in line[2:].split(" | "):
                if ": " not in pair:
                    errors.append(f"line {n}: bad key/value '{pair}'")
                    continue
                k, v = pair.split(": ", 1)
                current["meta"][k.strip()] = v.strip()
            continue
        if line.startswith("- "):
            m = BULLET_RE.match(line)
            if not m:
                errors.append(f"line {n}: bad bullet line: {line}")
                continue
            bid, tags, text = m.groups()
            bad = set(tags.split(",")) - KNOWN_TAGS
            if bad:
                errors.append(f"line {n}: unknown tag(s) {sorted(bad)}")
            if bid in bullets:
                errors.append(f"line {n}: duplicate bullet id {bid}")
            try:
                bullets[bid] = {"text": tex(text), "tags": tags.split(","), "entry": current}
            except ValueError as e:
                errors.append(f"line {n}: {e}")
            current["bullets"].append(bid)
            continue
        if line.strip():
            errors.append(f"line {n}: unexpected text inside an entry: {line}")
    return entries, bullets, errors


def heading(eid: str, e: dict) -> str:
    m = e["meta"]
    if "role" in m:
        return r"\JobHeading{%s}{%s}{%s}{%s}" % (
            tex(m["role"]), tex(m["date"]), tex(m["org"]), tex(m["place"]))
    if "venue" in m:
        return r"\PubHeading{%s}{%s}" % (tex(e["title"]), tex(m["venue"]))
    if "tech" in m:
        link = m.get("link", "none")
        link = "" if link == "none" else link
        return r"\ProjectHeading{%s}{%s}{%s}{%s}" % (
            tex(e["title"]), tex(m["tech"]), link, tex(m["date"]))
    return ""  # plain list (e.g. achievements)


def main() -> int:
    check_only = "--check" in sys.argv
    lines = SRC.read_text(encoding="utf-8").splitlines()
    if PRIVATE.exists():
        # "---" closes the last public entry so the private file starts clean.
        lines += ["---"] + PRIVATE.read_text(encoding="utf-8").splitlines()
        print("bank: including private/bullets.md")
    entries, bullets, errors = parse(lines)
    for eid, e in entries.items():
        m = e["meta"]
        need = (["role", "org", "date", "place"] if "role" in m
                else ["tech", "date"] if "tech" in m else [])
        errors += [f"entry {eid}: missing '{k}'" for k in need if k not in m]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    out = ["% AUTO-GENERATED from bullets.md by tools/build_bank.py. Do not edit."]
    for eid, e in entries.items():
        out.append(r"\expandafter\def\csname E@%s\endcsname{%s}" % (eid, heading(eid, e)))
    for bid, b in bullets.items():
        out.append(r"\expandafter\def\csname B@%s\endcsname{%s}" % (bid, b["text"]))
    print(f"bank: {len(entries)} entries, {len(bullets)} bullets")
    if not check_only:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
