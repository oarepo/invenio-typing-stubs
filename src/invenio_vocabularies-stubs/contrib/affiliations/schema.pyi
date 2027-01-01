# Written by rpte-stubs. Put changes into stubs.toml, not here. a2dca048aed9aa3c
from marshmallow.fields import List
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.url import URL as _URL

from ...services.schema import BaseVocabularySchema, ContribVocabularyRelationSchema, ModePIDFieldVocabularyMixin

class AffiliationSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    acronym: _SanitizedUnicode
    identifiers: _IdentifierSet
    name: _SanitizedUnicode
    country: _SanitizedUnicode
    country_name: _SanitizedUnicode
    location_name: _SanitizedUnicode
    website: _URL
    domains: List
    id: _SanitizedUnicode
    aliases: List
    status: _SanitizedUnicode
    types: List

class AffiliationRelationSchema(ContribVocabularyRelationSchema):
    ftf_name: str
    parent_field_name: str
    name: _SanitizedUnicode
    identifiers: _IdentifierSet
