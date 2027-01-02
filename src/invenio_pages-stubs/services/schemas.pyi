# Written by rpte-stubs. Put changes into stubs.toml, not here. 037cf457bfcaa63f
from typing import Any

from marshmallow import Schema
from marshmallow.fields import String
from marshmallow_utils.fields import SanitizedHTML as SanitizedHTML, TZDateTime as TZDateTime

class DynamicSanitizedHTML(SanitizedHTML):
    tags: list[str] | None
    attrs: dict[str, list[str]] | None

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _deserialize(self, value: Any, attr: str | None, data: Any, **kwargs: Any) -> str: ...

class PageSchema(Schema):
    id: String
    url: String
    title: String
    content: DynamicSanitizedHTML
    description: String
    lang: String
    template_name: String
    created: TZDateTime
    updated: TZDateTime
