# Written by rpte-stubs. Put changes into stubs.toml, not here. 562facfbc616b620
from typing import Any

from .sanitizedunicode import SanitizedUnicode as SanitizedUnicode

class SanitizedHTML(SanitizedUnicode):
    tags: list[str] | None
    attrs: dict[str, list[str]] | None

    def __init__(
        self, tags: list[str] | None = None, attrs: dict[str, list[str]] | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...
