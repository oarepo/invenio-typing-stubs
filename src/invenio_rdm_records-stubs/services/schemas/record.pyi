# Written by rpte-stubs. Put changes into stubs.toml, not here. 4f50533f70371db2
from collections.abc import Mapping
from typing import Any

from invenio_drafts_resources.services.records.schema import RecordSchema as RecordSchema
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import CustomFieldsSchema as CustomFieldsSchema
from invenio_requests.services.schemas import GenericRequestSchema as GenericRequestSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Dict, Integer, List, Nested, String
from marshmallow_utils.fields import (
    EDTFDateTimeString as EDTFDateTimeString,
    NestedAttribute as NestedAttribute,
    SanitizedUnicode as SanitizedUnicode,
)
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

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
    id: SanitizedUnicode
    timestamp: EDTFDateTimeString
    added_by: Nested
    note: SanitizedHTML

    class Meta:
        unknown: str

class RDMRecordSchema(RecordSchema, FieldPermissionsMixin, CleanReviewMixin):
    class Meta:
        unknown: str

    pids: Dict
    metadata: NestedAttribute
    custom_fields: NestedAttribute
    access: NestedAttribute
    files: NestedAttribute
    media_files: NestedAttribute
    revision: Integer
    versions: NestedAttribute
    parent: NestedAttribute
    is_published: Boolean
    status: String
    tombstone: Nested
    deletion_status: Nested
    internal_notes: List
    stats: NestedAttribute
    review: Nested
    field_dump_permissions: Mapping[str, str]
    field_load_permissions: Mapping[str, str]

    def default_nested(self, data: dict[str, Any]) -> dict[str, Any]: ...
    def hide_tombstone(self, data: dict[str, Any]) -> dict[str, Any]: ...
    def post_dump(self, data: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...
