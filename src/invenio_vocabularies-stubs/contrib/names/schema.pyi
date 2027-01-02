# Written by rpte-stubs. Put changes into stubs.toml, not here. 3515e8f3ae40b0a7
from typing import Any

from invenio_i18n import lazy_gettext as _
from marshmallow import post_dump, post_load, validates_schema
from marshmallow.fields import Dict, List, String
from marshmallow_utils.fields import IdentifierSet as IdentifierSet, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema as IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
)
from ..affiliations.schema import AffiliationRelationSchema as BaseAffiliationRelationSchema
from .config import names_schemes as names_schemes

class AffiliationRelationSchema(BaseAffiliationRelationSchema):
    acronym: SanitizedUnicode

    class Meta:
        unknown: str

class NameSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    internal_id: String
    name: SanitizedUnicode
    given_name: SanitizedUnicode
    family_name: SanitizedUnicode
    identifiers: IdentifierSet
    affiliations: List
    props: Dict

    @validates_schema
    def validate_names(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @validates_schema
    def validate_affiliations(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @post_load
    def update_name(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @post_dump
    def dump_name(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
