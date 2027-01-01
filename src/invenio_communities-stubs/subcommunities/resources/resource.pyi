# Written by rpte-stubs. Put changes into stubs.toml, not here. 50ffa049e2e26d78
from typing import Any

from flask_resources import Resource
from invenio_communities.subcommunities.resources.config import SubCommunityResourceConfig
from invenio_communities.subcommunities.services.service import SubCommunityService
from invenio_records_resources.resources.errors import ErrorHandlersMixin

type _JSON = dict[str, Any]

class SubCommunityResource(ErrorHandlersMixin, Resource):
    service: SubCommunityService
    config: SubCommunityResourceConfig  # type: ignore

    def __init__(self, config: SubCommunityResourceConfig, service: SubCommunityService) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def join(self) -> tuple[dict[str, Any], int]: ...
