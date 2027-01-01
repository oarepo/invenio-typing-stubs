# Written by rpte-stubs. Put changes into stubs.toml, not here. 152da6b340a3fa6f
from typing import Any

from flask_resources import (
    Resource as Resource,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_communities.subcommunities.resources.config import SubCommunityResourceConfig
from invenio_communities.subcommunities.services.service import SubCommunityService
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_view_args as request_view_args,
)

type _JSON = dict[str, Any]

class SubCommunityResource(ErrorHandlersMixin, Resource):
    service: SubCommunityService
    config: SubCommunityResourceConfig  # type: ignore

    def __init__(self, config: SubCommunityResourceConfig, service: SubCommunityService) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def join(self) -> tuple[dict[str, Any], int]: ...
