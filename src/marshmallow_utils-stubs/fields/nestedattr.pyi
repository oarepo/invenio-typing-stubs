# Written by rpte-stubs. Put changes into stubs.toml, not here. 1fb271f74e359a77
from collections.abc import Callable
from typing import Any

from marshmallow import fields

class AttributeAccessorFieldMixin:
    def get_value(self, obj: Any, attr: str, accessor: Callable[..., Any] | None = None, default: Any = ...) -> Any: ...

class NestedAttribute(AttributeAccessorFieldMixin, fields.Nested): ...
