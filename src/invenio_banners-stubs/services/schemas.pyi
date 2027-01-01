# Written by rpte-stubs. Put changes into stubs.toml, not here. 7bf287f2f65e3e9d
from typing import Any

from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from marshmallow import pre_load
from marshmallow.fields import Boolean, DateTime, String
from marshmallow_utils.fields.sanitizedhtml import SanitizedHTML as _SanitizedHTML
from marshmallow_utils.fields.tzdatetime import TZDateTime as _TZDateTime

class BannerSchema(BaseRecordSchema):
    message: _SanitizedHTML
    url_path: String
    category: String
    start_datetime: DateTime
    end_datetime: DateTime
    active: Boolean
    created: _TZDateTime
    updated: _TZDateTime

    @pre_load
    def change_none_to_string(self, data: dict[str, bool | str], **kwargs: Any) -> dict[str, bool | str | None]: ...
