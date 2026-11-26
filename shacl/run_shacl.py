"""Validate supply relations with SHACL and write a readable report.

Usage (from the folder holding the files):
    python run_shacl.py shapes.ttl gold_individuals.ttl [more data files ...]

Example runs:
    python run_shacl.py shapes.ttl gold_individuals.ttl
    python run_shacl.py shapes.ttl gold_individuals.ttl test_llm_extractions.ttl

All data files are loaded into one graph, so LLM relations can refer to the
gold passages and companies. Results are printed and saved to shacl_results.csv.
Requires:  pip install pyshacl
"""
import csv
import sys
from collections import Counter

from pyshacl import validate
from rdflib import Graph, Namespace

SH = Namespace("http://www.w3.org/ns/shacl#")


def short(term):
    text = str(term)
    return text.rsplit("#", 1)[-1] if "#" in text else text


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    shapes_file, data_files = sys.argv[1], sys.argv[2:]

    shapes = Graph().parse(shapes_file, format="turtle")
    data = Graph()
    for path in data_files:
        data.parse(path, format="turtle")
        print(f"Loaded {path}")
    print(f"Data graph: {len(data)} triples\n")

    conforms, report, _ = validate(data, shacl_graph=shapes, inference="none",
                                   abort_on_first=False, meta_shacl=False)

    rows = []
    for result in report.subjects(predicate=SH.resultSeverity):
        focus = report.value(result, SH.focusNode)
        message = report.value(result, SH.resultMessage)
        value = report.value(result, SH.value)
        path = report.value(result, SH.resultPath)
        rows.append({
            "focus_node": short(focus),
            "rule": str(message).split(":", 1)[0] if message else "",
            "message": str(message) if message else "",
            "path": short(path) if path else "",
            "value": short(value) if value is not None else "",
        })
    rows.sort(key=lambda r: (r["focus_node"], r["rule"]))

    print(f"Conforms: {conforms}")
    print(f"Violations: {len(rows)}\n")
    for r in rows:
        print(f"{r['focus_node']:<32} {r['rule']:<4} {r['message']}")

    if rows:
        print("\nViolations per rule:")
        for rule, count in sorted(Counter(r["rule"] for r in rows).items()):
            print(f"  {rule}: {count}")

    with open("shacl_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["focus_node", "rule", "message", "path", "value"])
        writer.writeheader()
        writer.writerows(rows)
    print("\nSaved shacl_results.csv")


if __name__ == "__main__":
    main()
