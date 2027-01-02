# Written by rpte-stubs. Put changes into stubs.toml, not here. 7655729050ebca2a
from typing import Any

from flask.wrappers import Response
from flask_resources import (
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference
from invenio_users_resources.resources.groups.config import GroupsResourceConfig
from invenio_users_resources.services.groups.service import GroupsService

type _JSON = dict[str, Any]

class GroupsResource(RecordResource):
    config: GroupsResourceConfig | type[GroupsResourceConfig]  # type: ignore
    service: GroupsService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def avatar(self) -> Response: ...
