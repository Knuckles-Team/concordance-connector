"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

WIKIDATA_API_ENTITY_CONTRACTS = (
    ToolUseContract(
        "wikidata_api-entity",
        (
            ToolStep(
                "wikidata_api_entity_json",
                params=("qid",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
WIKIDATA_API_ENTITY_LINKS = (
    SurfaceLink(
        "wikidata_api-entity",
        tools=("wikidata_api_entity_json",),
        prompts=("concordance-operator", "concordance-steward"),
        skills=("concordance-operations",),
    ),
)
