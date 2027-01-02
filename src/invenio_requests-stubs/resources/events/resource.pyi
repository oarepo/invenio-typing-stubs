# Written by rpte-stubs. Put changes into stubs.toml, not here. dab114bd6b5a8055
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_resources import (
    from_conf as from_conf,
    request_body_parser as request_body_parser,
    request_parser as request_parser,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_records_resources.resources.records.resource import (
    request_extra_args as request_extra_args,
    request_headers as request_headers,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference
from invenio_requests.resources.events.config import RequestCommentsResourceConfig
from invenio_requests.services.events.service import RequestEventsService

from ...customizations.event_types import CommentEventType as CommentEventType

type _JSON = dict[str, Any]

class RequestCommentsResource(RecordResource):
    list_view_args_parser: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
    item_view_args_parser: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
    search_args_parser: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
    data_parser: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]
    config: RequestCommentsResourceConfig | type[RequestCommentsResourceConfig]  # type: ignore
    service: RequestEventsService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def reply(self) -> tuple[dict[str, Any], int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def focused_list(self) -> tuple[dict[str, Any], int]: ...
    def get_replies(self) -> tuple[dict[str, Any], int]: ...
    def focused_replies(self) -> tuple[dict[str, Any], int]: ...
