# Written by rpte-stubs. Put changes into stubs.toml, not here. 1a1dd2b2fb9b5b87
from invenio_i18n import lazy_gettext as _
from marshmallow.fields import List
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.url import URL as _URL

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
)
from .config import affiliation_schemes as affiliation_schemes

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
