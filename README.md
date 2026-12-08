# SemRepo
[![Award](https://img.shields.io/badge/Award-1st%20Place%20%F0%9F%8F%86-2da44e)](https://saxfdm.de/de/open-data-award-2026/)
**UPDATE:** SemRepo won first place in the [SaxFDM Open Data Award 2026](https://saxfdm.de/de/open-data-award-2026/)! 🎉

## Overview
[**SemRepo**](https://semrepo.org/) is a large-scale RDF knowledge graph of GitHub repositories linked to scientific research. SemRepo captures fine-grained repository-level metadata (e.g., _contributors, issues, programming languages_) and interlinks this information with external scholarly knowledge graphs: repositories are connected to publications in [LPWC](https://linkedpaperswithcode.com/), authors are linked to their profiles in [SemOpenAlex](https://semopenalex.org/), and research artifacts (e.g., _datasets, experiments_) are linked via [MLSea KG](https://dtai-kg.github.io/MLSea-KGC/). SemRepo provides an open semantic infrastructure for large-scale analysis of software within the broader scientific research ecosystem.

1. **Data**: RDF data dumps are available via Zenodo [DOI:10.5281/zenodo.15399467](https://doi.org/10.5281/zenodo.15399467) and are periodically updated (see [Maintenance](#maintenance)).

2. **Query Services**: SemRepo is hosted in a public triple store with a SPARQL endpoint: [https://semrepo.org/sparql](https://semrepo.org/sparql). **_Please note that the endpoint is currently under maintenance and may not return the latest data._**

3. **Open-source Pipeline**: The complete source code for SemRepo construction is provided to support future extensions and customization. **_Please note that the construction pipeline is currently being reorganized to improve its structure and maintainability; for the latest update, refer to [semrepo-v2-dev](https://github.com/faerber-lab/SemRepo/tree/semrepo-v2-dev/) branch._**
 
🌐 Website: **[https://semrepo.org](https://semrepo.org/)**

## Contents

- [Ontology and Metadata Descriptions](#ontology-and-metadata-descriptions)
- [Key Statistics](#key-statistics)
- [Construction and Validation Pipeline](#construction-and-validation-pipeline)
- [Example Usage: CQs, Use Cases, Queries](#example-usage)
- [Repository Structure](#repository-structure)
- [License](#license)
- [FAIR, Sustainability, and Ethical Compliance](#fair-sustainability-and-ethical-compliance)
- [Citation](#citation)
- [Maintenance](#maintenance)

---


## Ontology and Metadata Descriptions

Following Linked Open Data and FAIR best practices, SemRepo provides machine-readable ontology and dataset metadata descriptions:

- [SemRepo Ontology (OWL)](./ontologies/SemRepo-ontology.owl)
- [VoID Description](./ontologies/VoID.ttl) — dataset statistics, interlinks, and access points
- [DCAT Metadata Description](./ontologies/SemRepo-DCAT.ttl) — dataset catalog and distribution metadata

![Knowledge Graph Schema](https://raw.githubusercontent.com/faerber-lab/SemRepo/main/assets/kg-schema.png)

## Key Statistics
- **Repository**: 197,566  
- **Issues**: 2,609,510  
- **Organization**: 12,879  
- **Package**: 95,505  
- **Forked Repository**: 2,468,660  
- **Person**: 2,916,508  
- **Topic**: 272,378  
- **Programming Language**: 387,284
- **Linkage to LPWC**: 197,566
- **Linkage to SemOpenAlex**: 11,867
- **Linkage to MLSea**: 148,185.... (and more)

_* as of April 2026, core classes only_

## Construction and Validation Pipeline

### Installation

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/faerber-lab/SemRepo.git
cd SemRepo
pip install -r requirements.txt
```
Ensure you are using Python 3.10 or higher. The pipeline then follows the following steps:

- **Repository and Metadata Harvesting**  
  We collect repository data and metadata using dedicated [scripts](./src/crawling-gitHub-metadata). An overview of the crawled dataset is available in [JSON format](./assets/khuangaf_awesome-chart-understanding.json).  
  To extract libraries and dependencies used in the code, we utilize [scripts](./src/extract-libraries-from-code) that clone each repository and parse source files to identify imported packages.

- **RDF Knowledge Graph Construction and Linking**  
  We construct the RDF knowledge graph and interlink it with external scholarly knowledge graphs using the provided [scripts](./src/making-repo-metadata-kg).

- **RDF Knowledge Graph Validation**  
  To validate the structural consistency of the knowledge graph, run the queries here: [missing properties checks](./assets/val-missingprop.sparql) and [datatypes checks](./assets/val-missingprop.sparql). These checks targeted various aspects of structural consistency, i.e., missing required properties, invalid or unexpected datatypes.

## Example Usage

We demonstrate and evaluate the utility of SemRepo through the following:

- **[Reproducibility and Sustainability Analysis Use Case](./usecase)**  
  We conduct an empirical reproducibility auditing study on a sample of 20,000 repositories from SemRepo that are linked to scientific publications. All resources for this use case are available in the [`usecase`](./usecase) directory.

- **[Competency Questions (CQs)](./CQs)**  
  We formulate competency questions based on expert knowledge from researchers and software engineers working with scientific software ecosystems and scholarly analytics workflows.
  
- **[Additional SPARQL Query Examples](./CQs/example-sparql-queries.pdf)**  
  A collection of additional SPARQL query examples.

## Repository Structure

- `/CQs` — competency questions
- `/assets` — figures and other assets
- `/ontologies` — OWL ontology and VoID files
- `/src` — source code
  - `/crawling-gitHub-metadata` — github crawling 
  - `/extract-libraries-from-code` — code dependencies and libraries harvesting
  - `/making-repo-metadata-kg` — kg construction and interlinking
- `/usecase` — SemRepo use cases i.e., reproducibility analysis
- requirements.txt

## License

- **Dataset**: [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
- **Ontology**: [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
- **Source Code**: [MIT License](https://opensource.org/licenses/MIT)

SemRepo is released under the CC0 license to maximize reuse and interoperability; users are nevertheless encouraged to cite the associated publication and dataset, see [Citation](#citation)).

## FAIR, Sustainability, and Ethical Compliance

SemRepo follows the FAIR data principles to support long-term usability, reproducibility, and integration within the scholarly data ecosystem. The dataset is publicly available via Zenodo, GitHub, and the project website through RDF dumps and a public SPARQL endpoint. Interoperability is ensured through open standards (RDF, OWL, SPARQL, VoID) and interlinking with external scholarly knowledge graphs, while reusability is supported through open licensing and the release of the full construction pipeline.

SemRepo provides versioned releases with periodic updates (approximately twice per year), accompanied by dissemination of each release via mailing list. SemRepo is constructed exclusively from publicly available software and scholarly metadata. We acknowledge that inherited biases and coverage limitations from upstream sources (e.g., GitHub and linked scholarly knowledge graphs) may affect representation across research communities and regions.

See details: [Open Science & Compliance Overview](https://semrepo.org/index.php/open-science/)

## Citation

If you use SemRepo, please cite the paper (_currently the preprint version; will be updated upon acceptance_):

```bibtex
@misc{semrepo,
      title={SemRepo: A Knowledge Graph for Research Software and Its Scholarly Ecosystem}, 
      author={Abdul Rafay and Yuni Susanti and David Lamprecht and Michael Färber},
      year={2026},
      eprint={2605.13310},
      archivePrefix={arXiv},
      primaryClass={cs.DL},
      url={https://arxiv.org/abs/2605.13310}, 
}
```

and/or the dataset:
```bibtex
@dataset{semrepoData,
  author= {Rafay, Abdul and Susanti, Yuni and Lamprecht, David and Färber, Michael},
  title        = {SemRepo: A Knowledge Graph for Research Software and Its Scholarly Ecosystem},
  month        = apr,
  year         = 2026,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.20084784},
  url          = {https://doi.org/10.5281/zenodo.20084784},
}
```

## Maintenance

SemRepo follows a versioned release cycle with periodic updates (anually, subject on resource availability), with each release announced via project website and Github. 

SemRepo is maintained by the [Faerber Lab Research Group](https://faerber-lab.github.io/) at ScaDS.AI, TU Dresden.  
📧 Contact: [michael.faerber@tu-dresden.de](mailto:michael.faerber@tu-dresden.de)
