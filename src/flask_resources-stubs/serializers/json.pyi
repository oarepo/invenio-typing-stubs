# Written by rpte-stubs. Put changes into stubs.toml, not here. 9d274e69cd162e36
import json
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from speaklater import _LazyString

from .base import BaseSerializer as BaseSerializer, MarshmallowSerializer as MarshmallowSerializer

type _JSON = dict[str, Any]

def flask_request_options() -> dict[str, bool | int]: ...

class JSONEncoder(json.JSONEncoder):
    def default(self, obj: Incomplete | _LazyString) -> str: ...

class JSONSerializer(BaseSerializer):
    _options: Callable[..., Incomplete] | dict[str, bool | int]
    _encoder: type[JSONEncoder]

    def __init__(self, encoder: Incomplete | None = None, options: dict[str, bool | int] | None = None) -> None: ...
    @property
    def dumps_options(self) -> dict[str, bool | int]: ...
    @property
    def encoder(self) -> type[JSONEncoder]: ...
    def serialize_object(self, obj: dict[int | str, Any]) -> str: ...
    def serialize_object_list(self, obj_list: _JSON | list[_JSON]) -> str: ...
