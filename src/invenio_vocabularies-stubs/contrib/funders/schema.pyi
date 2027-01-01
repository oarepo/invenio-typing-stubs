# Written by rpte-stubs. Put changes into stubs.toml, not here. d5bfb60a006fc7b9
from invenio_i18n import lazy_gettext as _
from marshmallow.fields import List
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
)
from .config import funder_schemes as funder_schemes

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
