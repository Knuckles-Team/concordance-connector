"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="wikidata_api_entity_json",
        source_id="wikidata_api_wikidata_entity",
        record_type="WikidataEntity",
        id_field="id",
        ontology_class="WikidataEntity",
        fields={"id": "id"},
    ),
    source_meta(
        tool="wikidata_sparql_sparql_query",
        source_id="wikidata_sparql_wikidata_sparql_result",
        record_type="WikidataSparqlResult",
        id_field="id",
        ontology_class="WikidataSparqlResult",
        fields={"id": "id"},
    ),
)
