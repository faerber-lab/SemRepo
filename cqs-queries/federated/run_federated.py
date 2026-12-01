"""
Runs the federated example queries (FQ-*.sparql) with RDFLib over SemRepo RDF
files; the SERVICE parts are sent to the live LPWC, SemOpenAlex and MLSea
endpoints. Results are written as CSV to execution-output-samples/.

Usage (from the repository root):
    python3 cqs-queries/federated/run_federated.py                  # sample-data/
    python3 cqs-queries/federated/run_federated.py <dir with .ttl files>
"""

import csv
import glob
import sys
import time
from pathlib import Path

from rdflib import Graph

HERE = Path(__file__).resolve().parent


def main(argv: list[str]) -> None:
    pattern = f"{argv[0]}/**/*.ttl" if argv else "sample-data/*/rdf/*.ttl"
    graph = Graph()
    for f in glob.glob(pattern, recursive=True):
        graph.parse(f, format="turtle")
    print(f"Loaded {len(graph):,} triples from {pattern}")

    out_dir = HERE / "execution-output-samples"
    out_dir.mkdir(exist_ok=True)
    for query_file in sorted(HERE.glob("FQ-*.sparql")):
        started = time.monotonic()
        try:
            result = graph.query(query_file.read_text())
            rows = list(result)
            with (out_dir / f"{query_file.stem}.csv").open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([str(v) for v in result.vars])
                writer.writerows([["" if x is None else str(x) for x in row] for row in rows])
            print(f"{query_file.stem}: {len(rows)} rows ({time.monotonic() - started:.1f} s)")
        except Exception as e:
            print(f"{query_file.stem}: ERROR {type(e).__name__}: {str(e)[:200]}")


if __name__ == "__main__":
    main(sys.argv[1:])
