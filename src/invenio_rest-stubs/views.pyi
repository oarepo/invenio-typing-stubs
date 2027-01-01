# Written by rpte-stubs. Put changes into stubs.toml, not here. ea76ed8135b7f40c
from collections.abc import Callable
from datetime import datetime
from functools import partial
from typing import Any

from flask.views import MethodView
from flask.wrappers import Response as _Response
from werkzeug.exceptions import HTTPException
from werkzeug.wrappers import Response as _Response2

from .errors import RESTException as RESTException, SameContentException as SameContentException

def create_api_errorhandler(**kwargs: Any) -> Callable[[HTTPException], _Response | _Response2]: ...

class ContentNegotiatedMethodView(MethodView):
    serializers: dict[str, Callable[..., _Response] | partial[_Response] | str] | None
    default_media_type: str
    default_method_media_type: dict[str, str]
    method_serializers: dict[str, dict[str, Callable[..., _Response] | str] | None]
    serializers_query_aliases: dict[str, str]

    def __init__(
        self,
        serializers: dict[str, Callable[..., _Response] | partial[_Response] | str] | None = None,
        method_serializers: dict[str, dict[str, Callable[..., _Response] | str] | None] | None = None,
        serializers_query_aliases: dict[str, str] | None = None,
        default_media_type: str | None = None,
        default_method_media_type: dict[str, str] | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def get_method_serializers(
        self, http_method: str
    ) -> tuple[dict[str, Callable[..., _Response] | partial[_Response] | str], str]: ...
    def _match_serializers_by_query_arg(
        self, serializers: dict[str, Callable[..., _Response] | partial[_Response] | str]
    ) -> Callable[..., _Response] | str | None: ...
    def _match_serializers_by_accept_headers(
        self, serializers: dict[str, Callable[..., _Response] | partial[_Response] | str], default_media_type: str
    ) -> Callable[..., _Response] | partial[_Response] | str | None: ...
    def match_serializers(
        self, serializers: dict[str, Callable[..., _Response] | partial[_Response] | str], default_media_type: str
    ) -> Callable[..., _Response] | partial[_Response] | str | None: ...
    def make_response(self, *args: Any, **kwargs: Any) -> _Response: ...
    def dispatch_request(self, *args: Any, **kwargs: Any) -> _Response: ...
    def check_etag(self, etag: str, weak: bool = False) -> None: ...
    def check_if_modified_since(self, dt: datetime, etag: str | None = None) -> None: ...
