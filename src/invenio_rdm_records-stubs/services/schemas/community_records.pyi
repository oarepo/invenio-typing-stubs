# Written by rpte-stubs. Put changes into stubs.toml, not here. 760784ae1a0e0208
from invenio_i18n import lazy_gettext as _
from marshmallow import Schema, validates
from marshmallow.fields import List, String
from marshmallow_utils.context import context_schema as context_schema

class RecordSchema(Schema):
    id: String

class CommunityRecordsSchema(Schema):
    records: List

    @validates("records")
    def validate_records(self, value: list[dict[str, str]]) -> None: ...
