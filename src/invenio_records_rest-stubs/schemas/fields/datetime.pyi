# Written by rpte-stubs. Put changes into stubs.toml, not here. b14092353fd971ce
from typing import Any

from marshmallow import fields
from marshmallow.utils import _Missing

class DateString(fields.Date):
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str | _Missing: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...
