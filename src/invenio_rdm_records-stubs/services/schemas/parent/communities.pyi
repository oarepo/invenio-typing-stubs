# Written by rpte-stubs. Put changes into stubs.toml, not here. 8b1e5c79970f5f98
from typing import Any

from marshmallow import Schema, post_dump
from marshmallow.fields import List, String

class CommunitiesSchema(Schema):
    ids: List
    default: String
    entries: List

    @post_dump
    def clear_none_values(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
