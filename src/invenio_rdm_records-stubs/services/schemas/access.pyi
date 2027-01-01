# Written by rpte-stubs. Put changes into stubs.toml, not here. 879b1daa01b31cbe
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.records.systemfields.access.field.record import RecordAccess
from marshmallow import Schema, validates, validates_schema
from marshmallow.fields import Boolean
from marshmallow.utils import _Missing
from marshmallow_utils.fields.isodate import ISODateString as _ISODateString
from marshmallow_utils.fields.nestedattr import NestedAttribute
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

class EmbargoSchema(Schema):
    active: Boolean
    until: _ISODateString
    reason: _SanitizedUnicode

    @validates_schema
    def validate_embargo(self, data: dict[str, bool | str | None], **kwargs: Any) -> None: ...

class AccessSchema(Schema):
    record: _SanitizedUnicode
    files: _SanitizedUnicode
    embargo: NestedAttribute
    status: _SanitizedUnicode

    def validate_protection_value(self, value: str, field_name: str) -> None: ...
    def get_attribute(self, obj: RecordAccess, key: str, default: _Missing) -> str: ...
    @validates("record")
    def validate_record_protection(self, value: str, data_key: None = None) -> None: ...
    @validates("files")
    def validate_files_protection(self, value: str, data_key: None = None) -> None: ...
