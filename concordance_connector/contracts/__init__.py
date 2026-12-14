"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .wikidata_api_entity import (
    WIKIDATA_API_ENTITY_CONTRACTS,
    WIKIDATA_API_ENTITY_LINKS,
)
from .wikidata_sparql_sparql import (
    WIKIDATA_SPARQL_SPARQL_CONTRACTS,
    WIKIDATA_SPARQL_SPARQL_LINKS,
)

CONTRACTS = (*WIKIDATA_API_ENTITY_CONTRACTS, *WIKIDATA_SPARQL_SPARQL_CONTRACTS)
LINKS = (*WIKIDATA_API_ENTITY_LINKS, *WIKIDATA_SPARQL_SPARQL_LINKS)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("wikidata_api-entity", "wikidata_sparql-sparql"),
    ),
)
