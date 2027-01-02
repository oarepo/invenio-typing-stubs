# Written by rpte-stubs. Put changes into stubs.toml, not here. 38e852f96f08107b
from invenio_i18n import lazy_gettext as _
from marshmallow.fields import List
from marshmallow_utils.fields import IdentifierSet as IdentifierSet, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema as IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
)
from .config import funder_schemes as funder_schemes

class FunderRelationSchema(ContribVocabularyRelationSchema):
    ftf_name: str
    parent_field_name: str
    name: SanitizedUnicode

class FunderSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    name: SanitizedUnicode
    country: SanitizedUnicode
    country_name: SanitizedUnicode
    location_name: SanitizedUnicode
    identifiers: IdentifierSet
    id: SanitizedUnicode
    acronym: SanitizedUnicode
    aliases: List
    status: SanitizedUnicode
    types: List
