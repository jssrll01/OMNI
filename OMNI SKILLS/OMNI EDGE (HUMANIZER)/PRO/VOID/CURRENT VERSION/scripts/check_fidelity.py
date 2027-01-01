#!/usr/bin/env python3
"""Flag meaning risks between a source and a rewrite.
Usage: python check_fidelity.py source.txt rewrite.txt
Flags are prompts to review, not proof of error. A clean run does not prove fidelity."""
import re, sys
from collections import Counter

PATTERNS = {
    "number": r"\d+(?:[.,:]\d+)*%?",
    "negation": r"\b(?:not|never|no|none|without|unless|except|cannot|hindi|huwag|wala)\b|n't\b",
    "strength": r"\b(?:may|might|could|can|should|must|will|some|all|always|usually)\b",
    "quote": r'"[^"]+"|“[^”]+”',
    "link": r"https?://[^\s)]+[^\s).,]",
    "citation": r"\([^()]*\b\d{4}\)|\[\d+\]",
}

def found(kind, text):
    flags = 0 if kind in ("quote", "link") else re.I
    text = text.replace("’", "'")
    if kind in ("negation", "strength"):
        text = re.sub(r"\bcan't\b", "cannot", text, flags=re.I)
        text = re.sub(r"\bwon't\b", "will not", text, flags=re.I)
    return Counter(m.lower() if flags else m for m in re.findall(PATTERNS[kind], text, flags))

def compare(source, rewrite):
    out = []
    for kind in PATTERNS:
        a, b = found(kind, source), found(kind, rewrite)
        if kind == "negation":
            if sum(a.values()) != sum(b.values()):
                out.append(f"negation count: {sum(a.values())} -> {sum(b.values())}")
            continue
        if a - b: out.append(f"{kind} missing: {sorted((a - b).elements())}")
        if b - a: out.append(f"{kind} added: {sorted((b - a).elements())}")
    return out

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    s, r = (open(p, encoding="utf-8").read() for p in sys.argv[1:])
    issues = compare(s, r)
    print("\n".join(issues) or "No flags. Still compare claim by claim.")
