# Written by rpte-stubs. Put changes into stubs.toml, not here. a3d541521d6c987d
from marshmallow.fields import List
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from ...services.schema import BaseVocabularySchema, ContribVocabularyRelationSchema, ModePIDFieldVocabularyMixin

class FunderRelationSchema(ContribVocabularyRelationSchema):
    ftf_name: str
    parent_field_name: str
    name: _SanitizedUnicode

class FunderSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    name: _SanitizedUnicode
    country: _SanitizedUnicode
    country_name: _SanitizedUnicode
    location_name: _SanitizedUnicode
    identifiers: _IdentifierSet
    id: _SanitizedUnicode
    acronym: _SanitizedUnicode
    aliases: List
    status: _SanitizedUnicode
    types: List
