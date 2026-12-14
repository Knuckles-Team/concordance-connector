# CONN-CONCORDANCE-CONNECTOR — Concordance connector

Owner: concordance-connector.

## Outcome

The Concordance connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Concordance.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Concordance operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Concordance tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Concordance upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Concordance record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which taxa and compounds in fieldguide and periodica resolve to the same concordance QIDs as the ships, places and minerals the fleet tracks?

- Join keys: GBIF taxon key, CAS, InChIKey and IMO numbers to QIDs
- OWL: WikidataEntity taxonIdentity core:Taxon; WikidataEntity chemicalIdentity core:ChemicalEntityTerm
- SHACL: every identity claim carries the cross-identifier it resolves
- UQL: SELECT ?e ?t WHERE { ?e a co:WikidataEntity ; co:taxonIdentity ?t }

The join properties the ontology declares for this question:

- `:taxonIdentity` joins `:WikidataEntity` onto the declared core class `core:Taxon`.
- `:chemicalIdentity` joins `:WikidataEntity` onto the declared core class `core:ChemicalEntityTerm`.

### CQ-2 Which stratigraph units and astrolabe bodies carry the place and sky identities concordance resolves?

- Join keys: Macrostrat unit names, MRDS deposit names and body names to QIDs
- OWL: WikidataEntity placeIdentity core:Place; WikidataEntity regionIdentity core:Region
- SHACL: every place identity resolves to a core place or region
- UQL: SELECT ?e ?p WHERE { ?e a co:WikidataEntity ; co:placeIdentity ?p }

The join properties the ontology declares for this question:

- `:placeIdentity` joins `:WikidataEntity` onto the declared core class `core:Place`.
- `:regionIdentity` joins `:WikidataEntity` onto the declared core class `core:Region`.

### CQ-3 Which deedline parcels and townsquare communities resolve through concordance jurisdictions?

- Join keys: parcel APNs, zoning codes and census geographies to QIDs
- OWL: WikidataEntity jurisdictionIdentity core:GeopoliticalEntity
- SHACL: every jurisdiction identity resolves to a geopolitical entity
- UQL: SELECT ?e ?g WHERE { ?e a co:WikidataEntity ; co:jurisdictionIdentity ?g }

The join properties the ontology declares for this question:

- `:jurisdictionIdentity` joins `:WikidataEntity` onto the declared core class `core:GeopoliticalEntity`.

### CQ-4 Which Wikidata SPARQL results carry the identity and cross-identifier facts the rest of the fleet joins on?

- Join keys: SPARQL result bindings to facility, well and pipeline identities
- OWL: WikidataSparqlResult queryResultDataset core:Dataset
- SHACL: every SPARQL result is filed as a dataset with its query
- UQL: SELECT ?r WHERE { ?r a co:WikidataSparqlResult ; co:queryResultDataset ?d }

The join properties the ontology declares for this question:

- `:queryResultDataset` joins `:WikidataSparqlResult` onto the declared core class `core:Dataset`.
