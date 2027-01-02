# Written by rpte-stubs. Put changes into stubs.toml, not here. 22a88dae90a0712f
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_resources import (
    Resource as Resource,
    from_conf as from_conf,
    request_body_parser as request_body_parser,
    request_parser as request_parser,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from flask_resources.resources import ResourceConfig
from invenio_records_resources.resources.records.config import RecordResourceConfig
from invenio_records_resources.services.base.service import Service
from invenio_records_resources.services.records.service import RecordService
from invenio_stats.proxies import current_stats as current_stats

from ..errors import ErrorHandlersMixin as ErrorHandlersMixin
from .utils import search_preference as search_preference

type _JSON = dict[str, Any]

request_data: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
request_read_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
request_view_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
request_headers: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
request_search_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
request_extra_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]

class RecordResource(ErrorHandlersMixin, Resource):
    service: RecordService
    config: RecordResourceConfig | type[RecordResourceConfig]  # type: ignore

    def __init__(self, config: RecordResourceConfig | type[ResourceConfig], service: Service) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
