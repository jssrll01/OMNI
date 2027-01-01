#!/usr/bin/env python3
"""Usage: python3 check_copy.py FILE [--limit N]
Reports length, placeholders, suspect phrases, claim flags, long sentences."""
import re, sys

SUSPECT = ["in today's fast-paced world", "unlock", "elevate", "game-changer",
           "seamless", "leverage", "revolutioni", "look no further", "next level"]
CLAIMS = [r"\bbest\b", r"#1\b", r"\bguarantee", r"\bfree\b", r"eco-friendly", r"\bcure"]

def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    limit = int(args[args.index("--limit") + 1]) if "--limit" in args else None
    text = open(args[0], encoding="utf-8").read().strip()
    low = text.lower().replace("\u2019", "'")
    print(f"characters: {len(text)}  words: {len(text.split())}")
    if limit:
        print(f"limit {limit}: {'OK' if len(text) <= limit else 'OVER by ' + str(len(text) - limit)}")
    print("placeholders:", re.findall(r"\[[^\]\n]{1,40}\]", text) or "none")
    print("suspect phrases:", [p for p in SUSPECT if p in low] or "none")
    print("claim flags:", [c for c in CLAIMS if re.search(c, low)] or "none")
    long = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) > 25]
    print("sentences over 25 words:", len(long))

if __name__ == "__main__":
    main()
