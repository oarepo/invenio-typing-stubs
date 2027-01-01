# Written by rpte-stubs. Put changes into stubs.toml, not here. 4d8179cd3b4edcef
from typing import Any

from flask.blueprints import Blueprint
from flask_resources import (
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_extra_args as request_extra_args,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference
from invenio_requests.resources.requests.config import RequestsResourceConfig
from invenio_requests.services.requests.service import RequestsService

type _JSON = dict[str, Any]

class RequestsResource(RecordResource):
    config: RequestsResourceConfig  # type: ignore
    service: RequestsService  # type: ignore

    def create_blueprint(self, **options: str) -> Blueprint: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def search_user_requests(self) -> tuple[dict[str, Any], int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def execute_action(self) -> tuple[dict[str, Any], int]: ...
    def lock_request(self) -> tuple[str, int]: ...
    def unlock_request(self) -> tuple[str, int]: ...
