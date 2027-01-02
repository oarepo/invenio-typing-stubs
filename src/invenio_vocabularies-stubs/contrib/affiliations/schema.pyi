# Written by rpte-stubs. Put changes into stubs.toml, not here. a4d23353e3abe977
from invenio_i18n import lazy_gettext as _
from marshmallow.fields import List
from marshmallow_utils.fields import URL as URL, IdentifierSet as IdentifierSet, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema as IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
)
from .config import affiliation_schemes as affiliation_schemes

class AffiliationSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    acronym: SanitizedUnicode
    identifiers: IdentifierSet
    name: SanitizedUnicode
    country: SanitizedUnicode
    country_name: SanitizedUnicode
    location_name: SanitizedUnicode
    website: URL
    domains: List
    id: SanitizedUnicode
    aliases: List
    status: SanitizedUnicode
    types: List

class AffiliationRelationSchema(ContribVocabularyRelationSchema):
    ftf_name: str
    parent_field_name: str
    name: SanitizedUnicode
    identifiers: IdentifierSet
