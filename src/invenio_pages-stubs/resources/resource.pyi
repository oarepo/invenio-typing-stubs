# Written by rpte-stubs. Put changes into stubs.toml, not here. de1e55b731454f29
from typing import Any

from flask_resources import (
    Resource as Resource,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_pages.resources.config import PageResourceConfig
from invenio_pages.services.service import PageService
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)

type _JSON = dict[str, Any]

class PageResource(Resource):
    service: PageService
    config: PageResourceConfig | type[PageResourceConfig]  # type: ignore

    def __init__(self, config: PageResourceConfig | type[PageResourceConfig], service: PageService) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[dict[str, Any], int]: ...
