# Written by rpte-stubs. Put changes into stubs.toml, not here. 68857a59be44fc62
from marshmallow import Schema
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

class PIDSchema(Schema):
    identifier: _SanitizedUnicode
    provider: _SanitizedUnicode
    client: _SanitizedUnicode
