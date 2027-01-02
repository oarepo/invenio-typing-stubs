# Written by rpte-stubs. Put changes into stubs.toml, not here. d8c520ef1ce1c971
from typing import Any

from flask_resources import (
    Resource as Resource,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_banners.resources.config import BannerResourceConfig
from invenio_banners.services.service import BannerService
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)

from .errors import ErrorHandlersMixin as ErrorHandlersMixin

type _JSON = dict[str, Any]

class BannerResource(ErrorHandlersMixin, Resource):
    service: BannerService
    config: BannerResourceConfig | type[BannerResourceConfig]  # type: ignore

    def __init__(self, config: BannerResourceConfig | type[BannerResourceConfig], service: BannerService) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[dict[str, Any], int]: ...
