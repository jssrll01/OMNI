#!/usr/bin/env python3
"""Lint a tab-separated deck (front TAB back). Usage: python3 check_cards.py deck.tsv
Checks form only. Correctness of answers must still be verified by hand."""
import re, sys

def norm(s):
    return " ".join(re.findall(r"\w+", s.lower()))

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    seen, issues, count = {}, [], 0
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            count += 1
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) != 2 or not all(x.strip() for x in parts):
                issues.append(f"line {n}: need exactly front TAB back")
                continue
            front, back = norm(parts[0]), norm(parts[1])
            if front in seen:
                issues.append(f"line {n}: duplicate of line {seen[front]}")
            seen.setdefault(front, n)
            if back and back not in ("true", "false", "yes", "no") and f" {back} " in f" {front} ":
                issues.append(f"line {n}: front leaks the answer")
            if len(parts[1].split()) > 25:
                issues.append(f"line {n}: back too long, split the card")
    print("\n".join(issues) or f"{count} cards passed form checks")
    sys.exit(1 if issues or not count else 0)

if __name__ == "__main__":
    main()
