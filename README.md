# SemRepo
[![Award](https://img.shields.io/badge/Award-1st%20Place%20%F0%9F%8F%86-2da44e)](https://saxfdm.de/de/open-data-award-2026/)

🏆 **Award:** SemRepo won **1st place in the [SaxFDM Open Data Award 2026](https://saxfdm.de/de/open-data-award-2026/)**! 🎉

> **📢 UPDATE (16.12.2026):** SemRepo has been updated to **SemRepo-V2**, see the summary of [key differences](#semrepo-v1-vs-semrepo-v2-key-differences). This README reflects the latest version. For the previous version, see [SemRepo v1.0.0](https://github.com/faerber-lab/SemRepo/tree/v1.0.0).


## Overview
[**SemRepo**](https://semrepo.org/) is a large-scale RDF knowledge graph of GitHub repositories linked to scientific research. SemRepo captures fine-grained repository-level metadata (e.g., _contributors, issues, programming languages_) and interlinks this information with external scholarly knowledge graphs: repositories are connected to publications in [LPWC](https://linkedpaperswithcode.com/) and [SemOpenAlex](https://semopenalex.org/), repository contributors are linked to their scholarly profiles in [SemOpenAlex](https://semopenalex.org/), and research artifacts (e.g., _datasets, experiments_) are linked via [MLSea KG](https://dtai-kg.github.io/MLSea-KGC/). **SemRepo-V2** features a redesigned ontology schema and enriched knowledge graph that addresses several limitations of its predecessor; see the summary of [key differences](#semrepo-v1-vs-semrepo-v2-key-differences): 
We provide the following resources:

1. **Data Dumps**: RDF dumps available on Figshare ([DOI:10.6084/m9.figshare.35397364](https://doi.org/10.6084/m9.figshare.35397364)) and Zenodo [DOI:10.5281/zenodo.15399467](https://doi.org/10.5281/zenodo.15399467). **_Zenodo Publication pending due to service disruption_; _we've contacted Zenodo and will update the DOI once service is restored_. Periodic updates are planned, see [Maintenance](#maintenance)).

2. **Query Services**: Public access to the SemRepo knowledge graph via a SPARQL endpoint: [https://semrepo.org/sparql](https://semrepo.org/sparql).

3. **Open-source Pipeline**: Complete source code for SemRepo construction, including data harvesting, interlinking, and validation, supporting reproducibility and future extensions.

🌐 Website: **[https://semrepo.org](https://semrepo.org/)**


## Contents

- [SemRepo-V1 vs. SemRepo-V2: Key Differences](#semrepo-v1-vs-semrepo-v2-key-differences)
- [Ontology and Metadata Descriptions](#ontology-and-metadata-descriptions)
- [Key Statistics](#key-statistics)
- [Construction and Validation Pipeline](#construction-and-validation-pipeline)
- [Query and Usage Examples](#query-and-usage-examples)
- [Repository Structure](#repository-structure)
- [License](#license)
- [Citation](#citation)
- [FAIR, Sustainability, and Ethical Compliance](#fair-sustainability-and-ethical-compliance)
- [Maintenance](#maintenance)

---

## SemRepo-V1 vs. SemRepo-V2: Key Differences

| Aspect | SemRepo-V1 | SemRepo-V2 |
|---|---|---|
| **Repository identity** | Repository identity and mutable metadata not distinguished | Separates persistent `Repository` entities from `RepositorySnapshot` entities with their mutable metadata (e.g., _stars_, _forks_, and _issues_ counts) and temporal information|
| **Account representation** | Includes accounts unrelated to contributions (e.g., _watchers_, _stargazers_) | Focuses on contribution-related accounts and adopts GitHub's account hierarchy for consistent representation |
| **Collection provenance** | Not modeled | Introduces `CollectionActivity` to record collection provenance and outcomes, and `SourceRepositoryLink` to track URL resolution and repository relocation; these provenance enabled the recovery of 13,384 (6.8%) repositories |
| **Repository activities** | _Issues_ only; _pull requests_ are not explicitly represented | Refines `Issue` modeling and introduces `PullRequest`; detailed temporal information (e.g., _creation_, _closing_, _merging_ timestamps) are included |
| **Repository characteristics** | As repository attributes with limited structural differentiation | Dedicated classes, e.g., `ProgrammingLanguages`, `License`, `Topic`, `Contribution` |
| **External link modeling** | Generic source–target links | Evidence-based scholarly linking: introduces `ExternalLink` entities along with linking methods, relationship types, confidence scores, and evidence indicators |
| **Author linking** | Strict exact-name matching | Improved matching: exact-name, reverse-name, and _fuzzy_ matching, achieving estimated precision 98.1% through human manual validation |
| **Publication linking** | Links publications to LPWC only | Extends publication linking to both LPWC and SemOpenAlex, enabling richer bibliographic analysis including citations and fine-grained topic analysis. Metadata (titles, publication dates, tasks, and research areas (covers 4,127 distinct tasks) are recorded |
| **External link coverage** | 357,618 external links | 1,031,952 external links |
| **Evaluation and validation** | Standard syntactic and structural validity | Comprehensive validation: Syntactic, SHACL-based structural constraints ([SHACL shapes](./ontologies/semrepo-v2-shapes.ttl)), and CQ-based domain coverage validation (50 CQs: [CQs and SPARQL queries](./cqs-queries)). External-link accuracy and coverage are evaluated separately. The construction pipeline is tested through 143 unit and integration tests, with documented issues and regression tests (see [test documentation](src/docs)) |
| **Deduplication** | URL-based deduplication | Improved deduplication: URL normalization+repository accessibility checks+cross-collection reconciliation; removing ~7,494 duplicate and/or failed repositories |
| **Dataset metadata** | VoID for dataset description | Extends metadata with DCAT and PROV-O alongside VoID |

## Ontology and Metadata Descriptions

Following Linked Open Data and FAIR best practices, SemRepo provides machine-readable ontology and dataset metadata descriptions:

- [SemRepo-V2 Ontology](./ontologies/semrepo-v2-ontology.ttl)
- [Metadata descriptions (DCAT, VoID, PROV-O)](./ontologies)

_The figure is not an exhaustive representation of all object and properties in the ontology_.

![Knowledge Graph Schema](./assets/semrepov2.png)

## Key Statistics

The following statistics are reported as of November 2026.

- **Repository**: 190,072
- **Repository Snapshot**: 190,072*
- **Issue**: 1,695,247
  - **Pull Request**: 1,583,073
- **External Link**: 1,031,952
- **Collection Activity**: 587,532
- **Contribution**: 507,372
- **Language Usage**: 425,515
- **Topic**: 50,230
- **GitHub Account**: 706,389
- **Linkage to LPWC**: 581,372
- **Linkage to MLSea**: 143,693
- **Linkage to SemOpenAlex**: 306,887
- **License**: 42
- ..... (more)

<!--
- **Source Repository Link**: 198,311
- **Programming Language**: 483
- **GitHub Bot**: 176
-->

*_As the current dump contains only a single collection run, the number of instances of Repository and RepositorySnapshot is currently identical._

## Construction and Validation Pipeline

See the detailed construction pipeline in [/src](./src).

### RDF Triple Store Setup (Virtuoso)

To explore the knowledge graph and query the data using SPARQL, the RDF data needs to be loaded into an RDF triple store. After downloading the full RDF dumps, extract the archive and load the RDF data into an RDF triple store. We provide setup examples for loading the graph into [Openlink Virtuoso RDF triple store](https://virtuoso.openlinksw.com/), see the detailed setup in [virtuoso](./virtuoso).

### Data Validation

SemRepo provides _SHACL shapes_ to validate RDF data against the ontology and enforce structural constraints, e.g., required properties, datatype restrictions, class consistency. The shapes are available: [semrepo-v2-shapes.ttl](./ontologies/semrepo-v2-shapes.ttl).

Additionally, SemRepo-V2's coverage and validity were evaluated using 50 expert-defined competency questions (CQs). Each CQ was translated into a SPARQL query, and the results were manually validated. See the [competency questions and SPARQL queries](./cqs-queries).

## Query and Usage Examples

We provide SPARQL query examples, including federated queries, for exploring SemRepo-V2 and its connections to external KGs; refer to [cqs-queries](./cqs-queries).

## Repository Structure

- `/assets` — figures and other materials
- `/cqs-queries` — competency questions and query examples
- `/ontologies` — Ontology and machine-readable data description files 
- `/sample-data` — SemRepo-V2 sample data dumps (.jsonl, .ttl)
- `/semrepo-v1` — Previous version of SemRepo
- `/src` — Complete implementation source code and documentation
- `/virtuoso` – Docker settings for the Virtuoso triple store.
- requirements.txt

## License

- **Dataset**: [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
- **Ontology**: [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
- **Source Code**: [MIT License](https://opensource.org/licenses/MIT)

SemRepo-V2 is released under the CC0 license to maximize reuse and interoperability; users are nevertheless encouraged to cite the associated publication and dataset, see [Citation](#citation).

## Citation

Figshare RDF Dump citation:

```
@article{semrepov2,
author = "Yuni Susanti and Göktuğ Varan and Michael Färber",
title = "{SemRepo-V2}",
year = "2026",
month = "12",
url = "https://figshare.com/articles/dataset/SemRepo-V2/35397364",
doi = "10.6084/m9.figshare.35397364.v1"
}
```

_citation to be updated upon acceptance_


## FAIR, Sustainability, and Ethical Compliance

SemRepo-V2 follows the FAIR data principles to support long-term usability of the resource. The dataset and its accompanying artefact are publicly available via Zenodo and Figshare, GitHub, and the project website through RDF dumps and public SPARQL endpoint. Interoperability is ensured through open standards (e.g., RDF, OWL, SHACL, SPARQL, VoID, DCAT) and interlinking with external scholarly knowledge graphs, while reusability is supported through open licensing and the release of the full construction pipeline. SemRepo provides versioned releases with periodic updates (annually or semi-annualy), accompanied by dissemination of each release via Github and website, see [Maintenance](#maintenance). 

SemRepo is constructed exclusively from publicly available software and scholarly metadata. We acknowledge that inherited biases and coverage limitations from upstream sources (e.g., GitHub and linked scholarly knowledge graphs) may affect representation across research communities and regions. See details: [Open Science & Compliance Overview](https://semrepo.org/index.php/open-science/)

## Maintenance

SemRepo-V2 follows a versioned release cycle with periodic updates (annually or semi-annually, subject to resource availability). We adopt a snapshot-based update strategy to ensure consistency across releases. Updates involve re-harvesting and reprocessing the existing collection to refresh metadata and external links, while collection expansion is planned approximately every 2–3 years. Both are subject to upstream data availability and infrastructure constraints. Each release will be announced on the project website and GitHub.

SemRepo is maintained by the [Faerber Lab Research Group](https://faerber-lab.github.io/) at ScaDS.AI, TU Dresden.  
📧 Contact: [michael.faerber@tu-dresden.de](mailto:michael.faerber@tu-dresden.de)
