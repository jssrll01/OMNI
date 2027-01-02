#!/usr/bin/env python3
"""SM-2 scheduler. CSV header: id,reps,interval,ease,grade  (grade 0-5, blank = not reviewed)
Usage: python3 sm2.py cards.csv --today YYYY-MM-DD [--exam YYYY-MM-DD]
A failed card (grade < 3) restarts at 1 day and keeps its ease."""
import argparse, csv, math, sys
from datetime import date, timedelta

def review(reps, interval, ease, q):
    if q < 3:
        return 0, 1, ease
    ease = max(1.3, ease + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)))
    reps += 1
    interval = 1 if reps == 1 else 6 if reps == 2 else math.ceil(round(interval * ease, 6))
    return reps, interval, ease

def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--today", required=True, type=date.fromisoformat)
    p.add_argument("--exam", type=date.fromisoformat)
    a = p.parse_args()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["id", "reps", "interval", "ease", "due"])
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            if not (r.get("grade") or "").strip():
                print(f"Row {n}: no grade, skipped", file=sys.stderr)
                continue
            try:
                q = int(r["grade"])
                reps, iv, ease = int(r["reps"]), int(r["interval"]), float(r["ease"])
                assert 0 <= q <= 5
            except Exception:
                sys.exit(f"Bad row {n}: {r}")
            reps, iv, ease = review(reps, iv, ease, q)
            due = a.today + timedelta(days=iv)
            if a.exam and a.exam > a.today:
                latest = max(a.today + timedelta(days=1), a.exam - timedelta(days=1))
                due = min(due, latest)
            out.writerow([r["id"], reps, iv, f"{ease:.2f}", due.isoformat()])

if __name__ == "__main__":
    main()
