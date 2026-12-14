"""MCP connector for Concordance."""

from scion_sdk.connector import Connector

from .api_client import WikidataApiApi, WikidataSparqlApi
from .auth import get_wikidata_api_client, get_wikidata_sparql_client

connector = Connector(
    api=WikidataApiApi,
    get_client=get_wikidata_api_client,
    tool_prefix="wikidata_api",
    verbose_targets=(
        {
            "client_cls": WikidataSparqlApi,
            "get_client": get_wikidata_sparql_client,
            "prefix": "wikidata_sparql",
        },
    ),
    instructions="Operate Concordance. Read before you change; confirm before you delete.",
)
