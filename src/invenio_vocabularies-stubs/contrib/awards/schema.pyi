# Written by rpte-stubs. Put changes into stubs.toml, not here. 6d9af6d88b05d3e9
from typing import Any

from marshmallow import Schema, validates_schema
from marshmallow.fields import Dict, List, Nested
from marshmallow_utils.fields.identifier import IdentifierSet as _IdentifierSet
from marshmallow_utils.fields.isodate import ISODateString as _ISODateString
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.url import URL as _URL

from ...services.schema import BaseVocabularySchema, ContribVocabularyRelationSchema, ModePIDFieldVocabularyMixin

class AwardOrganizationRelationSchema(ContribVocabularyRelationSchema):
    class Meta:
        unknown: str

    ftf_name: str
    parent_field_name: str
    name: _SanitizedUnicode
    organization: _SanitizedUnicode
    scheme: _SanitizedUnicode
    identifiers: _IdentifierSet

    @validates_schema
    def validate_relation_schema(self, data: dict[str, str], **kwargs: Any) -> None: ...

class AwardSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    identifiers: _IdentifierSet
    number: _SanitizedUnicode
    funder: Nested
    acronym: _SanitizedUnicode
    program: _SanitizedUnicode
    website: _URL
    short_description: Dict
    subjects: List
    organizations: List
    start_date: _ISODateString
    end_date: _ISODateString
    id: _SanitizedUnicode

class AwardRelationSchema(Schema):
    id: _SanitizedUnicode
    number: _SanitizedUnicode
    title: Dict
    identifiers: _IdentifierSet
    acronym: _SanitizedUnicode
    program: _SanitizedUnicode

    @validates_schema
    def validate_data(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FundingRelationSchema(Schema):
    funder: Nested
    award: Nested
