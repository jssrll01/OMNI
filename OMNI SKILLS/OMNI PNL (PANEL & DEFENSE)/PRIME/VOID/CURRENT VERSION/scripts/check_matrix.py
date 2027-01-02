#!/usr/bin/env python3
"""Lint and risk-sort a Q&A prep matrix (markdown table). Stdlib only.

Usage: python3 check_matrix.py matrix.md [words_per_minute]
Default speaking rate: 130 (an ASSUMPTION; time yourself and pass your own).
"""
import sys

ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def main(path, wpm):
    with open(path, encoding="utf-8") as f:
        rows = [cells(l) for l in f if l.strip().startswith("|")]
    if not rows:
        print("No table found.")
        return
    head = rows[0]
    need = ["Likely Question", "Risk Level", "30s Answer", "Evidence Anchor"]
    lost = [n for n in need if n not in head]
    if lost:
        print("Missing columns: " + ", ".join(lost))
        return
    items = []
    for n, row in enumerate(rows[2:], 1):
        if len(row) != len(head):
            print(f"Row {n}: wrong column count (is there a | inside a cell?)")
            continue
        d = dict(zip(head, row))
        if not d["Likely Question"]:
            continue
        issues = []
        risk = d["Risk Level"].upper()
        if risk not in ORDER:
            issues.append("risk must be HIGH, MEDIUM, or LOW")
        words = len(d["30s Answer"].split())
        secs = words * 60 / wpm
        if not words:
            issues.append("no answer")
        elif secs > 45:
            issues.append(f"too long, about {secs:.0f}s")
        if not d["Evidence Anchor"]:
            issues.append("no evidence anchor (use GAP if none)")
        elif "GAP" in d["Evidence Anchor"].upper():
            issues.append("evidence GAP: verify or concede")
        if "[" in d["30s Answer"]:
            issues.append("unfilled placeholder")
        items.append((ORDER.get(risk, 3), n, d["Likely Question"], risk, issues))
    if not items:
        print("No questions filled in.")
    for _, n, q, risk, issues in sorted(items):
        print(f"{risk or '?':6} #{n} {q} -> {'; '.join(issues) or 'ok'}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    else:
        try:
            rate = float(sys.argv[2]) if len(sys.argv) > 2 else 130.0
            if rate <= 0:
                raise ValueError("rate must be positive")
            main(sys.argv[1], rate)
        except (OSError, ValueError) as e:
            print(f"Input error: {e}")
