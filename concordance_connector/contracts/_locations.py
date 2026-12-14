"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "wikidata_api_wikidata_entity",
        ("WikidataEntity",),
        "CONCORDANCE_WIKIDATA_BASE_URL",
        "wikidata_api_entity_json",
        federation_key="id",
    ),
    DataLocation(
        "wikidata_sparql_wikidata_sparql_result",
        ("WikidataSparqlResult",),
        "CONCORDANCE_WDQS_BASE_URL",
        "wikidata_sparql_sparql_query",
        federation_key="id",
    ),
)
