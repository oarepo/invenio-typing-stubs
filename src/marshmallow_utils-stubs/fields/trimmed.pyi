# Written by rpte-stubs. Put changes into stubs.toml, not here. 7601606b6a9ea3db
from typing import Any

from marshmallow import fields

class TrimmedString(fields.String):
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
