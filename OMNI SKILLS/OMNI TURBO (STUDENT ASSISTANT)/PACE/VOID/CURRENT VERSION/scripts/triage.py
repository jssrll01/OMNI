#!/usr/bin/env python3
"""Allocate study hours before each exam.

Usage: python3 triage.py topics.csv --start YYYY-MM-DD --hours 2
CSV header: topic,exam_date,weight,mastery,hours_needed
weight: any positive number; mastery: 0 (new) to 1 (solid).
Study happens only on days before the exam date.
"""
import argparse, csv, sys
from datetime import date, timedelta

BLOCK = 0.5

def load(path):
    topics = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            try:
                t = dict(name=r["topic"].strip(), exam=date.fromisoformat(r["exam_date"].strip()),
                         w=float(r["weight"]), m=float(r["mastery"]), need=float(r["hours_needed"]))
                assert t["w"] > 0 and 0 <= t["m"] <= 1 and t["need"] > 0
            except Exception:
                sys.exit(f"Bad row {n}: {r}")
            t["left"] = t["need"]
            t["score"] = t["w"] * (1 - t["m"] + 0.1) / t["need"]
            topics.append(t)
    return topics

def plan(topics, start, hours):
    days = []
    day = start
    last = max(t["exam"] for t in topics)
    while day < last:
        free, got = hours, {}
        while free >= BLOCK:
            open_ = [t for t in topics if t["exam"] > day and t["left"] > 0]
            if not open_:
                break
            best = max(open_, key=lambda t: t["score"] / (t["exam"] - day).days)
            step = min(BLOCK, best["left"])
            best["left"] -= step
            free -= BLOCK
            got[best["name"]] = got.get(best["name"], 0) + step
        days.append((day, got))
        day += timedelta(days=1)
    return days

def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--start", required=True, type=date.fromisoformat)
    p.add_argument("--hours", required=True, type=float)
    a = p.parse_args()
    topics = load(a.csv)
    if not topics or a.hours < BLOCK:
        sys.exit("Need at least one topic and 0.5 hours per day.")
    print("| Day | Study (hours, ESTIMATE) |\n|---|---|")
    for d, got in plan(topics, a.start, a.hours):
        print(f"| {d:%a %d %b} | " + (", ".join(f"{k} {v:g}" for k, v in got.items()) or "free") + " |")
    short = [t for t in topics if t["left"] > 0]
    print("\nNot covered: " + (", ".join(f"{t['name']} {t['left']:g} h" for t in short) or "none"))

if __name__ == "__main__":
    main()
