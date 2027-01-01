# Written by rpte-stubs. Put changes into stubs.toml, not here. 0f3c19a6b7282fe5
from marshmallow import Schema, validates
from marshmallow.fields import Boolean, List, Nested, String

class CommunitySchema(Schema):
    id: String
    comment: Nested
    require_review: Boolean

class RecordCommunitiesSchema(Schema):
    communities: List

    @validates("communities")
    def validate_communities(self, value: list[dict[str, bool | str]]) -> None: ...
