#!/usr/bin/env python3
"""Compare two answer passes. Usage: python3 compare_passes.py pass1.txt pass2.txt
Each line: item number, a dot, then the answer. Example: 3. B
Exit code 1 means something needs resolving."""
import re
import sys


def load(path):
    items, dupes = {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*(\d+[a-z]?)[.)]\s*(.+?)\s*$", line)
            if not m:
                continue
            if m.group(1) in items:
                dupes.append(m.group(1))
            items[m.group(1)] = m.group(2)
    return items, dupes


def norm(s):
    return re.sub(r"\s+", " ", s.strip().rstrip(".")).casefold()


def order(k):
    return (int(re.match(r"\d+", k).group()), k)


def main(a, b):
    (p, dp), (q, dq) = load(a), load(b)
    if not p or not q:
        print("No numbered answers found in one of the files.")
        return 1
    bad = 0
    for k in sorted(set(p) | set(q), key=order):
        if k not in p or k not in q:
            status = "MISSING"
        else:
            status = "match" if norm(p[k]) == norm(q[k]) else "MISMATCH"
        bad += status != "match"
        print(f"{k} | {p.get(k, '-')} | {q.get(k, '-')} | {status}")
    if dp or dq:
        print("Duplicate numbers:", ", ".join(dp + dq))
        bad += 1
    print(f"{bad} to resolve")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
