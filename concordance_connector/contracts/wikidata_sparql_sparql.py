"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

WIKIDATA_SPARQL_SPARQL_CONTRACTS = (
    ToolUseContract(
        "wikidata_sparql-sparql",
        (
            ToolStep(
                "wikidata_sparql_sparql_query",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
WIKIDATA_SPARQL_SPARQL_LINKS = (
    SurfaceLink(
        "wikidata_sparql-sparql",
        tools=("wikidata_sparql_sparql_query",),
        prompts=("concordance-operator", "concordance-steward"),
        skills=("concordance-operations",),
    ),
)
