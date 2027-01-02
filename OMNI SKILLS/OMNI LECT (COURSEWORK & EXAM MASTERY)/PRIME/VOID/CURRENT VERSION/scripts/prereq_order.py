#!/usr/bin/env python3
"""Study order from prerequisites.
CSV header: concept,requires,weight   (requires: names separated by ';', may be empty)
Usage: python3 prereq_order.py concepts.csv"""
import csv, sys
from graphlib import TopologicalSorter, CycleError

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    graph, weight = {}, {}
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            name = (r.get("concept") or "").strip()
            if not name:
                sys.exit(f"Row {n}: missing concept")
            graph.setdefault(name, set()).update(
                x.strip() for x in (r.get("requires") or "").split(";") if x.strip())
            weight[name] = (r.get("weight") or "").strip()
    if not graph:
        sys.exit("No concepts found")
    extra = sorted({d for deps in graph.values() for d in deps} - set(graph))
    for x in extra:
        graph[x] = set()
    if extra:
        print("WARNING, prerequisites with no row:", ", ".join(extra))
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as e:
        sys.exit("CYCLE: " + " -> ".join(e.args[1]))
    down = {c: set() for c in graph}
    for c in reversed(order):
        for d in graph[c]:
            down[d] |= {c} | down[c]
    print("Study order:")
    for i, c in enumerate(order, 1):
        print(f"{i}. {c} (unlocks {len(down[c])}, weight {weight.get(c) or 'n/a'})")
    ids = {c: f"n{i}" for i, c in enumerate(order)}
    print("\n```mermaid\nflowchart TD")
    for c in order:
        label = c.replace('"', "'")
        print(f'  {ids[c]}["{label}"]')
        for d in sorted(graph[c]):
            print(f"  {ids[d]} --> {ids[c]}")
    print("```")

if __name__ == "__main__":
    main()
