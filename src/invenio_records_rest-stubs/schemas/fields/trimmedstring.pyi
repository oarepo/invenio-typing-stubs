# Written by rpte-stubs. Put changes into stubs.toml, not here. 96ff839e19cf3974
from typing import Any

from marshmallow import fields

class TrimmedString(fields.String):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...
