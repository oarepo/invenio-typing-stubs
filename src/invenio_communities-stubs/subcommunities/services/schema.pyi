# Written by rpte-stubs. Put changes into stubs.toml, not here. ad3480d5f58b8308
from typing import Any

from invenio_i18n import lazy_gettext as _
from marshmallow import Schema, post_load, pre_load
from marshmallow.fields import Nested, String

class MinimalCommunitySchema(Schema):
    slug: String
    title: String

    @post_load
    def load_default(self, data: dict[str, str], **kwargs: Any) -> dict[str, Any]: ...

class SubcommunityRequestSchema(Schema):
    community_id: String
    community: Nested

    @pre_load
    def validate(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
