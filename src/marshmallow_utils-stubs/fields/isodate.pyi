# Written by rpte-stubs. Put changes into stubs.toml, not here. b820098a1b2dbd60
from typing import Any

from marshmallow import fields
from marshmallow.utils import _Missing

class ISODateString(fields.Date):
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> _Missing | str: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
