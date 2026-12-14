"""The place each Concordance upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import WikidataApiApi, WikidataSparqlApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_wikidata_api_http = client_factory(
    url_env="CONCORDANCE_WIKIDATA_BASE_URL",
    auth=NoAuth(),
    tls="wikidata_api",
    delegation=True,
)

_wikidata_sparql_http = client_factory(
    url_env="CONCORDANCE_WDQS_BASE_URL",
    auth=NoAuth(),
    tls="wikidata_sparql",
    delegation=True,
)


def get_wikidata_api_client() -> WikidataApiApi:
    """Return the wikidata_api client over the SDK-governed HTTP client."""
    return WikidataApiApi(_wikidata_api_http())


def get_wikidata_sparql_client() -> WikidataSparqlApi:
    """Return the wikidata_sparql client over the SDK-governed HTTP client."""
    return WikidataSparqlApi(_wikidata_sparql_http())
