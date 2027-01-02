#!/usr/bin/env python3
"""Weighted decision matrix with gates, dominance, and flip test. Stdlib only.

Usage: python3 decision_matrix.py input.json
       python3 decision_matrix.py --example
"""
import json
import sys

EXAMPLE = {
    "criteria": [
        {"name": "cost", "weight": 5, "source": "PROPOSED"},
        {"name": "ease", "weight": 3, "source": "PROPOSED"},
        {"name": "growth", "weight": 2, "source": "PROPOSED"},
    ],
    "options": [
        {"name": "A", "gates": {"within budget": True},
         "scores": {"cost": 4, "ease": 3, "growth": 2}, "risk": {"likelihood": 2, "severity": 3}},
        {"name": "B", "gates": {"within budget": True},
         "scores": {"cost": 2, "ease": 4, "growth": 5}, "risk": {"likelihood": 3, "severity": 3}},
    ],
}


def total(option, weights):
    return sum(w * option["scores"][c] for c, w in weights.items())


def run(data):
    weights = {c["name"]: c["weight"] for c in data["criteria"]}
    if len(weights) != len(data["criteria"]):
        raise ValueError("duplicate criterion names")
    if any(w < 0 for w in weights.values()) or sum(weights.values()) <= 0:
        raise ValueError("weights must be non-negative with a positive sum")

    live = []
    for o in data["options"]:
        gates = o.get("gates", {})
        if any(v is False for v in gates.values()):
            print(f"OUT   {o['name']}: failed gate")
            continue
        unknown = [g for g, v in gates.items() if v is None]
        if unknown:
            print(f"NOTE  {o['name']}: conditional on {', '.join(unknown)}")
        live.append(o)
    if not live:
        print("No option passes the gates.")
        return

    missing = []
    for o in live:
        for c in weights:
            s = o["scores"].get(c)
            if s is None:
                missing.append(f"{o['name']}/{c}")
            elif not 1 <= s <= 5:
                raise ValueError(f"score out of 1-5: {o['name']}/{c}")

    scale = sum(weights.values())
    if missing:
        print("No winner: missing scores for " + ", ".join(missing))
        for o in live:
            lo, hi = (sum(w * (o["scores"].get(c) or d) for c, w in weights.items()) / scale
                      for d in (1, 5))
            print(f"RANGE {o['name']}: {lo:.2f} to {hi:.2f}")
        return

    ranked = sorted(live, key=lambda o: total(o, weights), reverse=True)
    for o in ranked:
        r = o.get("risk")
        risk = f"risk L{r['likelihood']} S{r['severity']}" if r else "risk not rated"
        print(f"SCORE {o['name']}: {total(o, weights) / scale:.2f}  ({risk})")

    for a in live:
        for b in live:
            if a is not b and all(a["scores"][c] >= b["scores"][c] for c in weights) \
                    and any(a["scores"][c] > b["scores"][c] for c in weights):
                print(f"DOM   {a['name']} dominates {b['name']} on scores")

    equal = {c: 1 for c in weights}
    best_equal = max(total(o, equal) for o in live)
    print("EQUAL weights leader: " +
          ", ".join(o["name"] for o in live if total(o, equal) == best_equal))

    if len(ranked) < 2:
        return
    top = ranked[0]
    tied = [o["name"] for o in ranked if abs(total(o, weights) - total(top, weights)) < 1e-9]
    if len(tied) > 1:
        print("TIE   " + ", ".join(tied))
        return

    print("FLIP  single weight change needed to tie the leader:")
    found = False
    for other in ranked[1:]:
        gap = total(top, weights) - total(other, weights)
        for c, w in weights.items():
            diff = other["scores"][c] - top["scores"][c]
            if diff and w + gap / diff >= 0:
                found = True
                print(f"      {other['name']}: {c} {w:g} -> {w + gap / diff:.2f}")
    if not found:
        print("      none; no single weight change alters the leader")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
    elif sys.argv[1] == "--example":
        run(EXAMPLE)
    else:
        try:
            with open(sys.argv[1]) as f:
                run(json.load(f))
        except (OSError, ValueError, KeyError, TypeError) as e:
            print(f"Input error: {e}")
