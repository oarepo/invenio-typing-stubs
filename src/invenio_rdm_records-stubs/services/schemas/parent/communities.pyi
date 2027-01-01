# Written by rpte-stubs. Put changes into stubs.toml, not here. e73edc9e93d09fe4
from typing import Any

from invenio_communities.communities.schema import CommunitySchema as CommunitySchema
from marshmallow import Schema, post_dump
from marshmallow.fields import List, String

class CommunitiesSchema(Schema):
    ids: List
    default: String
    entries: List

    @post_dump
    def clear_none_values(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
