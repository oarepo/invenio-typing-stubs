# Written by rpte-stubs. Put changes into stubs.toml, not here. cf4873e1a014065e
from typing import Any

from flask_resources import (
    Resource as Resource,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_rdm_records.oaiserver.resources.config import OAIPMHServerResourceConfig
from invenio_rdm_records.oaiserver.services.services import OAIPMHServerService
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)

type _JSON = dict[str, Any]

class OAIPMHServerResource(ErrorHandlersMixin, Resource):
    service: OAIPMHServerService
    config: OAIPMHServerResourceConfig  # type: ignore

    def __init__(self, config: OAIPMHServerResourceConfig, service: OAIPMHServerService) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def read_formats(self) -> tuple[dict[str, dict[str, Any]], int]: ...
