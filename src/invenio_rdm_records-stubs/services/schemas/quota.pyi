# Written by rpte-stubs. Put changes into stubs.toml, not here. d547d3776bbf7b81
from marshmallow import Schema
from marshmallow.fields import Integer
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

class QuotaSchema(Schema):
    quota_size: Integer
    max_file_size: Integer
    notes: _SanitizedUnicode

class UserQuotaSchema(QuotaSchema):
    max_additional_quota_size: Integer
