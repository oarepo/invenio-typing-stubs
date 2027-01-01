# Written by rpte-stubs. Put changes into stubs.toml, not here. 54f449a02a1fe1d2
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response
from flask_resources import (
    from_conf as from_conf,
    request_parser as request_parser,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_communities.communities.resources.config import CommunityResourceConfig
from invenio_communities.communities.services.service import CommunityService
from invenio_communities.errors import LogoFileNotFoundError as LogoFileNotFoundError
from invenio_communities.proxies import current_communities as current_communities
from invenio_files_rest.errors import StorageError as StorageError
from invenio_records_resources.resources.files.resource import request_stream as request_stream
from invenio_records_resources.resources.records.resource import (
    RecordResource as RecordResource,
    request_data as request_data,
    request_extra_args as request_extra_args,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference

type _JSON = dict[str, Any]

request_community_requests_search_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]

class CommunityResource(RecordResource):
    config: CommunityResourceConfig  # type: ignore
    service: CommunityService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search_user_communities(self) -> tuple[dict[str, Any], int]: ...
    def search_community_requests(self) -> tuple[dict[str, Any], int]: ...
    def rename(self) -> tuple[dict[str, Any], int]: ...
    def read_logo(self) -> Response: ...
    def update_logo(self) -> tuple[dict[str, Any], int]: ...
    def delete(self) -> tuple[str, int]: ...
    def restore_community(self) -> tuple[dict[str, Any], int]: ...
    def delete_logo(self) -> tuple[str, int]: ...
    def featured_communities_search(self) -> tuple[dict[str, Any], int]: ...
    def featured_list(self) -> tuple[dict[str, dict[str, Any]], int]: ...
    def featured_create(self) -> tuple[dict[str, int | str], int]: ...
    def featured_update(self) -> tuple[dict[str, int | str], int]: ...
    def featured_delete(self) -> tuple[str, int]: ...
    def search_subcommunities(self) -> tuple[dict[str, Any], int]: ...
