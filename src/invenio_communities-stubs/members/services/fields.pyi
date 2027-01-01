# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f0271fe86d47136
from typing import Any

from flask_babel.speaklater import LazyString
from marshmallow import fields
from werkzeug.local import LocalProxy

from ...roles import Role

class RoleField(fields.Str):
    default_error_messages: dict[str, LazyString]
    roles: LocalProxy

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Role: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str | None: ...
