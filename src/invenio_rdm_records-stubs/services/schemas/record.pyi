# Written by rpte-stubs. Put changes into stubs.toml, not here. ad48c7f4adde53cc
from typing import Any

from invenio_drafts_resources.services.records.schema import RecordSchema as RecordSchema
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import CustomFieldsSchema as CustomFieldsSchema
from invenio_requests.services.schemas import GenericRequestSchema as GenericRequestSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Dict, Integer, List, Nested, String
from marshmallow_utils.fields.edtfdatestring import EDTFDateTimeString as _EDTFDateTimeString
from marshmallow_utils.fields.nestedattr import NestedAttribute as _NestedAttribute
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.permissions import FieldPermissionsMixin

from .access import AccessSchema as AccessSchema
from .fields import SanitizedHTML as SanitizedHTML
from .files import FilesSchema as FilesSchema
from .metadata import MetadataSchema as MetadataSchema
from .parent import RDMParentSchema as RDMParentSchema
from .parent.access import Agent as Agent
from .pids import PIDSchema as PIDSchema
from .review import CleanReviewMixin as CleanReviewMixin
from .stats import StatsSchema as StatsSchema
from .tombstone import DeletionStatusSchema as DeletionStatusSchema, TombstoneSchema as TombstoneSchema
from .versions import VersionsSchema as VersionsSchema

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
