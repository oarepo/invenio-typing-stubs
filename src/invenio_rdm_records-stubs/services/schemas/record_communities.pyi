# Written by rpte-stubs. Put changes into stubs.toml, not here. 04abf97d4b0801de
from invenio_i18n import lazy_gettext as _
from invenio_requests.customizations import CommentEventType as CommentEventType
from marshmallow import Schema, validates
from marshmallow.fields import Boolean, List, Nested, String
from marshmallow_utils.context import context_schema as context_schema

class CommunitySchema(Schema):
    id: String
    comment: Nested
    require_review: Boolean

class RecordCommunitiesSchema(Schema):
    communities: List

    @validates("communities")
    def validate_communities(self, value: list[dict[str, bool | str]]) -> None: ...
