# Written by rpte-stubs. Put changes into stubs.toml, not here. 68038b984fdb6d4a
from typing import Any

from marshmallow import fields

from ..html import (
    ALLOWED_HTML_ATTRS as ALLOWED_HTML_ATTRS,
    ALLOWED_HTML_TAGS as ALLOWED_HTML_TAGS,
    sanitize_html as sanitize_html,
)

class SanitizedHTML(fields.String):
    tags: list[str] | None
    attrs: dict[str, list[str]] | None

    def __init__(
        self, tags: list[str] | None = None, attrs: dict[str, list[str]] | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> Any: ...
