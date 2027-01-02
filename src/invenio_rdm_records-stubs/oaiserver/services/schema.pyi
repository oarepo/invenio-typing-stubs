# Written by rpte-stubs. Put changes into stubs.toml, not here. f2522eb898b4b512
from invenio_i18n import lazy_gettext as _
from marshmallow import Schema
from marshmallow.fields import Boolean, DateTime, Integer, String, Url
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

class OAIPMHMetadataFormat(Schema):
    id: String
    schema: Url
    namespace: Url

class OAIPMHSetSchema(Schema):
    description: SanitizedUnicode
    name: SanitizedUnicode
    search_pattern: SanitizedUnicode
    spec: SanitizedUnicode
    created: DateTime
    updated: DateTime
    system_created: Boolean
    id: Integer

    class Meta:
        unknown: str
