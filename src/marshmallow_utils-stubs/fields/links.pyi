# Written by rpte-stubs. Put changes into stubs.toml, not here. 1a4f06bf35868d48
from collections.abc import Callable
from typing import Any

from marshmallow import fields
from uritemplate import URITemplate

from ..context import context_schema as context_schema

type _JSON = dict[str, Any]

class Links(fields.Field):
    _CHECK_ATTRIBUTE: bool

    def _serialize(self, value: Any, attr: str | None, obj: Any, *args: Any, **kwargs: Any) -> _JSON: ...

def always(*args: Any, **kwargs: Any) -> bool: ...

class Link(fields.Field):
    _CHECK_ATTRIBUTE: bool
    template: URITemplate | None
    permission: str | None
    params: Callable[[Any], _JSON] | None
    when: Callable[..., bool]

    def __init__(
        self,
        template: URITemplate | None = None,
        params: Callable[[Any], _JSON] | None = None,
        permission: str | None = None,
        when: Callable[..., bool] = ...,
        **kwargs: Any,
    ) -> None: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, *args: Any, **kwargs: Any) -> Any: ...
