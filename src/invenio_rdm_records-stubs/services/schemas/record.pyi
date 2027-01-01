# Written by rpte-stubs. Put changes into stubs.toml, not here. 5f0daa79bfff9712
from typing import Any

from invenio_drafts_resources.services.records.schema import RecordSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Dict, Integer, List, Nested, String
from marshmallow_utils.fields.edtfdatestring import EDTFDateTimeString as _EDTFDateTimeString
from marshmallow_utils.fields.nestedattr import NestedAttribute as _NestedAttribute
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.permissions import FieldPermissionsMixin

from .fields import SanitizedHTML
from .review import CleanReviewMixin

def validate_scheme(scheme: str) -> None: ...

class InternalNoteSchema(Schema):
    id: _SanitizedUnicode
    timestamp: _EDTFDateTimeString
    added_by: Nested
    note: SanitizedHTML

    class Meta:
        unknown: str

class RDMRecordSchema(RecordSchema, FieldPermissionsMixin, CleanReviewMixin):
    class Meta:
        unknown: str

    pids: Dict
    metadata: _NestedAttribute
    custom_fields: _NestedAttribute
    access: _NestedAttribute
    files: _NestedAttribute
    media_files: _NestedAttribute
    revision: Integer
    versions: _NestedAttribute
    parent: _NestedAttribute
    is_published: Boolean
    status: String
    tombstone: Nested
    deletion_status: Nested
    internal_notes: List
    stats: _NestedAttribute
    review: Nested
    field_dump_permissions: dict[str, str]
    field_load_permissions: dict[str, str]

    def default_nested(self, data: dict[str, Any]) -> dict[str, Any]: ...
    def hide_tombstone(self, data: dict[str, Any]) -> dict[str, Any]: ...
    def post_dump(self, data: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...
