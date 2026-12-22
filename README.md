# concordance-connector

![PyPI - Version](https://img.shields.io/pypi/v/concordance-connector)
![PyPI - License](https://img.shields.io/pypi/l/concordance-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/concordance-connector)

> Resolves shared identities and cross-identifiers for entities through Wikidata entity records and its SPARQL endpoint.

## Overview

The connector serves the Wikidata entity and SPARQL interfaces over MCP, one tool per operation, one prefix per interface. It only reads, and it needs no key. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

Example question: "Which Wikidata item is caffeine, and what are its CAS number and InChIKey?"

Wikidata is an independent project. This connector is not affiliated with it.

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `wikidata_api_entity_json` | Entity data as JSON by QID |
| `wikidata_sparql_sparql_query` | Run a SPARQL query against Wikidata |

## Data sources

Declared in `concordance_connector/connector_sources.py` and served as `connector://resources`. A declaration names the tool and its record class. Loading these records into a knowledge graph has not been tested yet.

| Source | Tool | Record type |
|---|---|---|
| `wikidata_api_wikidata_entity` | `wikidata_api_entity_json` | `WikidataEntity` |
| `wikidata_sparql_wikidata_sparql_result` | `wikidata_sparql_sparql_query` | `WikidataSparqlResult` |

## Installation

```bash
pip install concordance-connector
concordance-connector --transport stdio
```

For HTTP, `concordance-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

Set both addresses before the first call. These are the public ones:

```bash
export CONCORDANCE_WIKIDATA_BASE_URL=https://www.wikidata.org
export CONCORDANCE_WDQS_BASE_URL=https://query.wikidata.org
```

| Variable | Kind | Meaning |
|---|---|---|
| `CONCORDANCE_WIKIDATA_BASE_URL` | Endpoint, required | The address of the Wikidata entity data interface. |
| `CONCORDANCE_WDQS_BASE_URL` | Endpoint, required | The address of the Wikidata SPARQL endpoint. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/concordance-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/concordance-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
