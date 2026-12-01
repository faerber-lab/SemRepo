# Federated SPARQL queries (SemRepo v2)

Example queries that combine SemRepo v2 with the three knowledge graphs it links
to, using SPARQL 1.1 `SERVICE` clauses. They run on a SemRepo v2 SPARQL endpoint
(or any SPARQL engine with the SemRepo RDF loaded) that is allowed to call
external endpoints.

| Query | Knowledge graphs | Question |
|---|---|---|
| [FQ-01](FQ-01-lpwc-tasks-conferences.sparql) | SemRepo, LPWC | For the most-starred repositories: which papers do they implement, at which conference were they published, which tasks do they address? |
| [FQ-02](FQ-02-semopenalex-citations.sparql) | SemRepo, SemOpenAlex | How often are the implemented papers cited, compared with the repositories' stars and forks? |
| [FQ-03](FQ-03-semopenalex-authors-institutions.sparql) | SemRepo, SemOpenAlex | Which contributors are SemOpenAlex authors, with their h-index, institution and country? |
| [FQ-04](FQ-04-mlsea-software.sparql) | SemRepo, MLSea | What does MLSea record about the software of a repository? |
| [FQ-05](FQ-05-all-three-kgs.sparql) | SemRepo, LPWC, SemOpenAlex, MLSea | Conference (LPWC), citation count (SemOpenAlex) and MLSea scientific work of a repository's paper |

Endpoints: LPWC `https://linkedpaperswithcode.com/sparql`, SemOpenAlex
`https://semopenalex.org/sparql`, MLSea-KG `https://w3id.org/mlsea-kg`.

## Notes on the SemRepo v2 schema

- Links to other knowledge graphs are `sr:ExternalLink` resources. The target is
  stored as an `xsd:anyURI` literal in `sr:linkTarget`, so it is turned into an
  IRI before the `SERVICE` call: `BIND (IRI(STR(?target)) AS ?paper)`.
- `sr:targetKnowledgeGraph` ("LPWC", "SemOpenAlex", "MLSea") and
  `sr:linkRelationType` (e.g. "official implementation of", "same person as")
  select the kind of link. They are compared with `STR()` so that the queries
  work whether the engine treats them as plain or `xsd:string` literals.
- Each query first selects a small set of repositories in a sub-query
  (`LIMIT`) and only then calls the external endpoints, to keep the number of
  remote requests small.
- LPWC links its papers to SemOpenAlex works and MLSea scientific works with
  `owl:sameAs`; FQ-05 uses these links to reach all three knowledge graphs.

## Running the examples

`run_federated.py` runs all queries with RDFLib over the RDF in `sample-data/`
(or another directory) and writes the results to `execution-output-samples/`.
By default RDFLib sends a `SERVICE` block once, without the values bound by the
rest of the query; the script makes it send one request per solution with these
values (a bind join), so the remote endpoints only receive small queries. It
also works around an RDFLib issue with several `SERVICE` blocks in one query
(RDFLib sends all of them to the endpoint of the first block):

```bash
python3 cqs-queries/federated/run_federated.py
```

The MLSea-KG endpoint returned "502 Bad Gateway" on 1 December 2026, so FQ-04
could not be tested at that time. FQ-05 takes the MLSea IRI from LPWC and does
not call the MLSea endpoint.