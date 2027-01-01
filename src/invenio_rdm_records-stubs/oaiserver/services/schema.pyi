# Written by rpte-stubs. Put changes into stubs.toml, not here. 01440af77b18f3bb
from marshmallow import Schema
from marshmallow.fields import Boolean, DateTime, Integer, String, Url
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

class OAIPMHMetadataFormat(Schema):
    id: String
    schema: Url
    namespace: Url

class OAIPMHSetSchema(Schema):
    description: _SanitizedUnicode
    name: _SanitizedUnicode
    search_pattern: _SanitizedUnicode
    spec: _SanitizedUnicode
    created: DateTime
    updated: DateTime
    system_created: Boolean
    id: Integer

    class Meta:
        unknown: str
