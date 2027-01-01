# Written by rpte-stubs. Put changes into stubs.toml, not here. ae52b34e4d754736
from typing import Any

from flask_babel.speaklater import LazyString
from marshmallow import fields

class ReferenceString(fields.Field):
    default_error_messages: dict[str, LazyString]

    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> dict[str, str]: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str: ...
