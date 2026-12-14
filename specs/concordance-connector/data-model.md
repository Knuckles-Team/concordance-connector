# CONN-CONCORDANCE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-CONCORDANCE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `concordance_connector/ontology/concordance.ttl`.

## Record classes

- `WikidataEntity` (Wikidata Entity) rolls up onto `core:Concept`.
  - Source `wikidata_api_wikidata_entity` read by `wikidata_api_entity_json`; the id is `id`; fields: `id` from `id`.
- `WikidataSparqlResult` (Wikidata Sparql Result) rolls up onto `core:SearchResult`, `core:Concept`.
  - Source `wikidata_sparql_wikidata_sparql_result` read by `wikidata_sparql_sparql_query`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `taxonIdentity` joins `WikidataEntity` onto the core class `Taxon`.
- `chemicalIdentity` joins `WikidataEntity` onto the core class `ChemicalEntityTerm`.
- `placeIdentity` joins `WikidataEntity` onto the core class `Place`.
- `regionIdentity` joins `WikidataEntity` onto the core class `Region`.
- `jurisdictionIdentity` joins `WikidataEntity` onto the core class `GeopoliticalEntity`.
- `queryResultDataset` joins `WikidataSparqlResult` onto the core class `Dataset`.
