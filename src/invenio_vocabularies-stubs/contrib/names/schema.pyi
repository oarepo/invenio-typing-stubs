# Written by rpte-stubs. Put changes into stubs.toml, not here. 821a921452639742
from typing import Any

from marshmallow import post_dump, post_load, validates_schema
from marshmallow.fields import Dict, List, String
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from ...services.schema import BaseVocabularySchema, ModePIDFieldVocabularyMixin
from ..affiliations.schema import AffiliationRelationSchema as BaseAffiliationRelationSchema

class AffiliationRelationSchema(BaseAffiliationRelationSchema):
    acronym: _SanitizedUnicode

    class Meta:
        unknown: str

class NameSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    internal_id: String
    name: _SanitizedUnicode
    given_name: _SanitizedUnicode
    family_name: _SanitizedUnicode
    identifiers: _IdentifierSet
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
