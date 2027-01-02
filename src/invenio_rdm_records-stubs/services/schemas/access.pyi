# Written by rpte-stubs. Put changes into stubs.toml, not here. 1c565ac5bc58b770
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.records.systemfields.access.field.record import RecordAccess
from marshmallow import Schema, validates, validates_schema
from marshmallow.fields import Boolean
from marshmallow.utils import _Missing
from marshmallow_utils.fields import ISODateString as ISODateString, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.fields.nestedattr import NestedAttribute as NestedAttribute

class EmbargoSchema(Schema):
    active: Boolean
    until: ISODateString
    reason: SanitizedUnicode

    @validates_schema
    def validate_embargo(self, data: dict[str, bool | str | None], **kwargs: Any) -> None: ...

class AccessSchema(Schema):
    record: SanitizedUnicode
    files: SanitizedUnicode
    embargo: NestedAttribute
    status: SanitizedUnicode

    def validate_protection_value(self, value: str, field_name: str) -> None: ...
    def get_attribute(self, obj: RecordAccess, key: str, default: _Missing) -> str: ...
    @validates("record")
    def validate_record_protection(self, value: str, data_key: None = None) -> None: ...
    @validates("files")
    def validate_files_protection(self, value: str, data_key: None = None) -> None: ...
