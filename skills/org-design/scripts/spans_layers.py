#!/usr/bin/env python3
"""Spans and layers from an HR export (CSV). Standard library only, no network.

Usage:
  python3 spans_layers.py export.csv --id position_id --manager manager_id
      [--unit department] [--type employment_type --exclude vacancy,contractor]
      [--narrow N] [--wide N] [--min-group N]

Reads only the columns named on the command line. Prints a Markdown report of
counts. It never prints a row, an identifier or a name, and it sets no
threshold of its own: --narrow and --wide come from the user or are left out.
"""
import argparse
import csv
import statistics
import sys
from collections import Counter, defaultdict


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("csv_path")
    p.add_argument("--id", required=True, help="column holding the position or employee id")
    p.add_argument("--manager", required=True, help="column holding the manager's id")
    p.add_argument("--unit", help="column to group by, such as department or country")
    p.add_argument("--type", help="column holding the employment or row type")
    p.add_argument("--exclude", default="", help="comma-separated values of --type to leave out")
    p.add_argument("--narrow", type=int, help="report managers with this many direct reports or fewer")
    p.add_argument("--wide", type=int, help="report managers with this many direct reports or more")
    p.add_argument("--min-group", type=int, default=0, help="suppress units smaller than this")
    a = p.parse_args()

    with open(a.csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("No rows read.")
    for col in filter(None, [a.id, a.manager, a.unit, a.type]):
        if col not in rows[0]:
            sys.exit(f"Column not found: {col}. Columns present: {', '.join(rows[0])}")

    excluded = {v.strip().lower() for v in a.exclude.split(",") if v.strip()}
    excluded_count = Counter()
    blank_ids = 0
    manager_of, unit_of, duplicates = {}, {}, 0
    for r in rows:
        rid = (r[a.id] or "").strip()
        kind = (r[a.type] or "").strip().lower() if a.type else ""
        if not rid:
            blank_ids += 1
        elif kind in excluded:
            excluded_count[kind] += 1
        elif rid in manager_of:
            duplicates += 1  # first row kept
        else:
            manager_of[rid] = (r[a.manager] or "").strip()
            unit_of[rid] = (r[a.unit] or "").strip() or "(blank)" if a.unit else ""

    roots = [i for i, m in manager_of.items() if not m]
    self_managed = [i for i, m in manager_of.items() if m == i]
    orphans = [i for i, m in manager_of.items() if m and m != i and m not in manager_of]
    reports = defaultdict(list)
    for i, m in manager_of.items():
        if m in manager_of and m != i:
            reports[m].append(i)

    layer = {}
    frontier = [(i, 1) for i in roots + self_managed + orphans]
    while frontier:
        nxt = []
        for i, depth in frontier:
            if i not in layer:
                layer[i] = depth
                nxt.extend((c, depth + 1) for c in reports.get(i, []))
        frontier = nxt
    in_cycle = [i for i in manager_of if i not in layer]

    spans = {m: len(c) for m, c in reports.items() if m in layer}
    out = print
    out("# Spans and layers\n")
    out("## Rows\n")
    out(f"- Rows read: {len(rows)}")
    for kind, n in sorted(excluded_count.items()):
        out(f"- Left out, type '{kind}': {n}")
    out(f"- Positions analysed: {len(manager_of)}")
    out("\n## Data issues\n")
    out(f"- Rows with a blank id (left out): {blank_ids}")
    out(f"- Duplicate ids (first row kept): {duplicates}")
    out(f"- Blank manager id (treated as a top of the structure): {len(roots)}")
    out(f"- Manager id not found among analysed positions (treated as a separate top): {len(orphans)}")
    out(f"- Own id given as manager: {len(self_managed)}")
    out(f"- In a reporting loop (left out of layers and spans): {len(in_cycle)}")
    if len(roots) + len(orphans) + len(self_managed) != 1:
        out("- More than one top, or none: layers below are counted from each top separately. Resolve before quoting them.")

    out("\n## Layers\n")
    out(f"Layers, counting the top as layer 1: {max(layer.values(), default=0)}\n")
    out("| Layer | Positions | With direct reports | Without |")
    out("|---|---|---|---|")
    for d in sorted(set(layer.values())):
        ids = [i for i, v in layer.items() if v == d]
        m = sum(1 for i in ids if i in spans)
        out(f"| {d} | {len(ids)} | {m} | {len(ids) - m} |")

    out("\n## Spans (direct reports per position that has any)\n")
    if spans:
        v = sorted(spans.values())
        out(f"- Positions with direct reports: {len(v)}")
        out(f"- Minimum {v[0]}, median {statistics.median(v):g}, mean {statistics.mean(v):.1f}, maximum {v[-1]}")
        out(f"- With exactly one direct report: {v.count(1)}")
        if a.narrow is not None:
            out(f"- At or below the user's narrow threshold ({a.narrow}): {sum(1 for x in v if x <= a.narrow)}")
        if a.wide is not None:
            out(f"- At or above the user's wide threshold ({a.wide}): {sum(1 for x in v if x >= a.wide)}")
        out("\n| Direct reports | Positions |")
        out("|---|---|")
        for k, n in sorted(Counter(v).items()):
            out(f"| {k} | {n} |")

    if a.unit:
        out(f"\n## By {a.unit}\n")
        out("| Unit | Positions | With direct reports | Median span | Maximum span | Deepest layer | One direct report |")
        out("|---|---|---|---|---|---|---|")
        small = 0
        for u in sorted(set(unit_of.values())):
            ids = [i for i in layer if unit_of[i] == u]
            if len(ids) < a.min_group:
                small += 1
                continue
            s = [spans[i] for i in ids if i in spans]
            med = f"{statistics.median(s):g}" if s else "-"
            out(f"| {u} | {len(ids)} | {len(s)} | {med} | {max(s, default='-')} | {max((layer[i] for i in ids), default='-')} | {s.count(1)} |")
        if small:
            out(f"\nUnits below the minimum group size of {a.min_group}, not shown: {small}")


if __name__ == "__main__":
    main()
