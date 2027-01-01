# Written by rpte-stubs. Put changes into stubs.toml, not here. 5b49be8cca451358
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response as _Response
from flask_resources.serializers.base import MarshmallowSerializer
from flask_resources.serializers.csv import CSVSerializer
from flask_resources.serializers.json import JSONSerializer

type _JSON = dict[str, Any]

def response_handler(many: bool = False) -> Callable[..., Incomplete]: ...

class ResponseHandler:
    serializer: MarshmallowSerializer | CSVSerializer | JSONSerializer
    headers: Callable[..., Incomplete] | None

    def __init__(
        self,
        serializer: MarshmallowSerializer | CSVSerializer | JSONSerializer,
        headers: Callable[..., Incomplete] | None = None,
    ) -> None: ...
    def make_headers(
        self, obj_or_list: _JSON | list[_JSON] | None, code: int, many: bool = False
    ) -> dict[str, str]: ...
    def make_response(
        self, obj_or_list: _JSON | list[_JSON] | _Response | None, code: int, many: bool = False
    ) -> _Response: ...
