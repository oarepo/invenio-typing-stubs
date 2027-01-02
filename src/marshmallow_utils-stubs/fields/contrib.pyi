# Written by rpte-stubs. Put changes into stubs.toml, not here. 8687fa587a565684
from collections.abc import Callable
from typing import Any

from marshmallow import fields

def _get_func_args(func: Any) -> list[str] | None: ...

class Function(fields.Function):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
    def _call_or_raise(self, func: Callable[..., Any], value: Any, attr: str | None, data: Any = None) -> Any: ...

class Method(fields.Method):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
