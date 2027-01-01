# Written by rpte-stubs. Put changes into stubs.toml, not here. cc61594c4839641c
from invenio_i18n import lazy_gettext as _
from marshmallow import Schema, validates
from marshmallow.fields import List, String

class RecordSchema(Schema):
    id: String

class CommunityRecordsSchema(Schema):
    records: List

    @validates("records")
    def validate_records(self, value: list[dict[str, str]]) -> None: ...
