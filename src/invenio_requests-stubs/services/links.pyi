# Written by rpte-stubs. Put changes into stubs.toml, not here. ab14ab0d89ce9bb2
from collections.abc import Callable
from typing import Any, NotRequired, type_check_only

from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services import EndpointLink as EndpointLink
from invenio_records_resources.services.base.links import ConditionalLink, _LinkKeys
from invenio_requests.customizations.request_types import RequestType
from invenio_requests.records.api import Request, RequestEvent
from invenio_requests.services.permissions import PermissionPolicy

type _LinkContext = _LinkKeys | dict[str, Any]
type _RequestLinkContext = _RequestLinkKeys | dict[str, Any]

@type_check_only
class _RequestLinkKeys(_LinkKeys, extra_items=Any):
    request: NotRequired[Request]
    request_type: NotRequired[RequestType | None]
    request_event: NotRequired[RequestEvent | None]

class RequestEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(record: Request, vars: dict[str, Identity | str | type[PermissionPolicy]]) -> None: ...

class RequestTypeDependentEndpointLink(EndpointLink):
    _key: str
    _request_retriever: Callable[[Request | RequestEvent, _LinkContext], Request | None]
    _request_type_retriever: Callable[[Request | RequestEvent, _LinkContext], RequestType | None]
    _request_event_retriever: Callable[[Request | RequestEvent, _LinkContext], RequestEvent | None]
    _anchor_func: Callable[[Request | RequestEvent, _RequestLinkContext], str | None]

    def __init__(
        self,
        key: str,
        request_retriever: Callable[..., Any] = ...,
        request_type_retriever: Callable[..., Any] = ...,
        request_event_retriever: Callable[..., Any] = ...,
        anchor: Callable[[Request | RequestEvent, _RequestLinkContext], str | None] = ...,
    ) -> None: ...
    def _get_uniform_context(self, obj: Record, context: _LinkContext) -> _RequestLinkContext: ...
    def _retrieve_endpoint_link(self, obj: Record, context: _RequestLinkContext) -> ConditionalLink | EndpointLink: ...
    def should_render(self, obj: Record, context: _LinkContext) -> bool: ...
    def expand(self, obj: Record, context: _LinkContext) -> str: ...

class RequestListOfCommentsEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(record: Request, vars: dict[str, Identity | str | type[PermissionPolicy]]) -> None: ...

class RequestSingleCommentEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(obj: RequestEvent, vars: dict[str, Identity | RequestType | Request | str]) -> None: ...

class ActionsEndpointLinks:
    _endpoint_link: RequestEndpointLink

    def __init__(self, endpoint_link: RequestEndpointLink) -> None: ...
    def should_render(self, obj: Request, context: _LinkContext) -> bool: ...
    def expand(self, obj: Request, context: _LinkContext) -> dict[str, str]: ...
