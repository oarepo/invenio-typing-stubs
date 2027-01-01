# Written by rpte-stubs. Put changes into stubs.toml, not here. 527f9492c269fd3d
from collections.abc import Callable
from typing import Any

from invenio_records.api import Record
from marshmallow import fields
from marshmallow.utils import _Missing

def _get_func_args(func: Callable[..., Any] | type[Any]) -> list[str]: ...

class Function(fields.Function):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> _Missing | str: ...
    def _call_or_raise(
        self,
        func: Callable[[Any], Any] | Callable[[Any, Any], Any] | Callable[[Any, Any, Any], Any],
        value: dict[str, Any] | int | _Missing | str,
        attr: str,
        data: dict[str, Any] | Record | None = None,
    ) -> _Missing | str: ...

class Method(fields.Method):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> _Missing | str: ...
