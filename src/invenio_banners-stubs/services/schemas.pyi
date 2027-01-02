# Written by rpte-stubs. Put changes into stubs.toml, not here. c576e59c1819e611
from typing import Any

from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from marshmallow import pre_load
from marshmallow.fields import Boolean, DateTime, String
from marshmallow_utils.fields import SanitizedHTML as SanitizedHTML, TZDateTime as TZDateTime

class BannerSchema(BaseRecordSchema):
    message: SanitizedHTML
    url_path: String
    category: String
    start_datetime: DateTime
    end_datetime: DateTime
    active: Boolean
    created: TZDateTime
    updated: TZDateTime

    @pre_load
    def change_none_to_string(self, data: dict[str, bool | str], **kwargs: Any) -> dict[str, bool | str | None]: ...
