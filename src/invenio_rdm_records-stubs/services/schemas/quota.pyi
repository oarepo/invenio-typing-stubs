# Written by rpte-stubs. Put changes into stubs.toml, not here. a5c3da73dde2ec89
from marshmallow import Schema
from marshmallow.fields import Integer
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

class QuotaSchema(Schema):
    quota_size: Integer
    max_file_size: Integer
    notes: SanitizedUnicode

class UserQuotaSchema(QuotaSchema):
    max_additional_quota_size: Integer
