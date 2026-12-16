"""
Runs the federated example queries (FQ-*.sparql) with RDFLib over SemRepo RDF
files; the SERVICE parts are sent to the live LPWC, SemOpenAlex and MLSea
endpoints. Results are written as CSV to execution-output-samples/.

Usage (from the repository root):
    python3 cqs-queries/federated/run_federated.py                  # sample-data/
    python3 cqs-queries/federated/run_federated.py <dir with .ttl files>
    python3 cqs-queries/federated/run_federated.py --debug FQ-05    # log the SERVICE requests of one query
"""

import csv
import glob
import re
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


def _service_blocks(text: str) -> list[tuple[str, str]]:
    """(endpoint IRI, full 'SERVICE <iri> { ... }' text) for every SERVICE block, in order."""
    blocks, pos = [], 0
    while True:
        m = re.search(r"SERVICE\s*<([^>]+)>\s*\{", text[pos:], re.I)
        if not m:
            return blocks
        start, i, depth = pos + m.start(), pos + m.end(), 1
        while depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        blocks.append((m.group(1), text[start:i]))
        pos = i


def _fix_service_strings(node, blocks: list) -> None:
    """RDFLib stores the text of the *first* SERVICE block of a query in every
    SERVICE node, so with two SERVICE blocks both calls go to the first endpoint.
    Each node gets the text of its own block (matched by endpoint IRI, in order)."""
    if isinstance(node, CompValue):
        if node.name == "ServiceGraphPattern":
            for i, (iri, block) in enumerate(blocks):
                if iri == str(node.get("term")):
                    node["service_string"] = block
                    blocks.pop(i)
                    break
        for v in node.values():
            _fix_service_strings(v, blocks)
    elif isinstance(node, (list, tuple)):
        for x in node:
            _fix_service_strings(x, blocks)


def _log_service_requests() -> None:
    """Prints method, size, the end of the query and the start of the response of each SERVICE call."""
    import rdflib.plugins.sparql.evaluate as evaluate
    from urllib.parse import parse_qs, urlparse

    original = evaluate.urlopen

    def logged(request):
        method = "POST" if request.data else "GET"
        query = (parse_qs(request.data.decode()) if request.data else parse_qs(urlparse(request.full_url).query))["query"][0]
        response = original(request)
        body = response.read()
        print(f"   {method} {urlparse(request.full_url).netloc} | query {len(query)} chars | ...{query[-250:]!r}")
        print(f"   response {response.status}: {body[:400]!r}")

        class Replay:
            status = response.status

            def read(self):
                return body
        return Replay()

    evaluate.urlopen = logged


def main(argv: list[str]) -> None:
    only = None
    if "--debug" in argv:
        only = argv[argv.index("--debug") + 1]
        argv = [a for a in argv if a not in ("--debug", only)]
        _log_service_requests()
    pattern = f"{argv[0]}/**/*.ttl" if argv else "sample-data/*/rdf/*.ttl"
    graph = Graph()
    for f in glob.glob(pattern, recursive=True):
        graph.parse(f, format="turtle")
    print(f"Loaded {len(graph):,} triples from {pattern}")

    out_dir = HERE / "execution-output-samples"
    out_dir.mkdir(exist_ok=True)
    for query_file in sorted(HERE.glob(f"{only}*.sparql" if only else "FQ-*.sparql")):
        started = time.monotonic()
        try:
            text = query_file.read_text()
            query = prepareQuery(text)
            _fix_service_strings(query.algebra, _service_blocks(text))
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