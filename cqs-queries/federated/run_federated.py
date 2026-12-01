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
import socket
import sys
import time
from pathlib import Path

from rdflib import Graph
from rdflib.plugins.sparql import prepareQuery
from rdflib.plugins.sparql.parserutils import CompValue

HERE = Path(__file__).resolve().parent
socket.setdefaulttimeout(120)   # a remote endpoint that does not answer must not block the run


def _has_service(node) -> bool:
    if isinstance(node, CompValue):
        return node.name == "ServiceGraphPattern" or any(_has_service(v) for v in node.values())
    if isinstance(node, (list, tuple)):
        return any(_has_service(x) for x in node)
    return False


def _bind_join_services(node) -> None:
    """RDFLib evaluates a SERVICE block once, without the bindings of the preceding
    patterns, i.e. it would ask the remote endpoint for *all* matching resources.
    Marking the join as lazy makes RDFLib call the endpoint once per solution with
    the bound variables passed as VALUES (a bind join), as SPARQL engines do."""
    if isinstance(node, CompValue):
        if node.name == "Join" and _has_service(node.get("p2")):
            node["lazy"] = True
        for v in node.values():
            _bind_join_services(v)
    elif isinstance(node, (list, tuple)):
        for x in node:
            _bind_join_services(x)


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
            query = prepareQuery(query_file.read_text())
            _bind_join_services(query.algebra)
            result = graph.query(query)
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