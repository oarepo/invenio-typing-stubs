# Written by rpte-stubs. Put changes into stubs.toml, not here. 868748c4b6de1e39
from datetime import timezone, timezone as _timezone
from typing import Any

from marshmallow import fields

class TZDateTime(fields.DateTime):
    timezone: _timezone

    def __init__(self, timezone: _timezone = ..., format: str = "iso", **kwargs: Any) -> None: ...
    def _serialize(self, value: Any, attr: str | None, obj: Any, **kwargs: Any) -> str | None: ...
