# Written by rpte-stubs. Put changes into stubs.toml, not here. 447bcd441a483dfb
from marshmallow import Schema
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

class PIDSchema(Schema):
    identifier: SanitizedUnicode
    provider: SanitizedUnicode
    client: SanitizedUnicode
