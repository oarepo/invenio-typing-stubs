# Written by rpte-stubs. Put changes into stubs.toml, not here. 28ce7391f977f2ff
from typing import Any

from invenio_i18n import lazy_gettext as _
from marshmallow import Schema, validates_schema
from marshmallow.fields import Dict, List, Nested
from marshmallow_utils.fields import (
    URL as URL,
    IdentifierSet as IdentifierSet,
    ISODateString as ISODateString,
    SanitizedUnicode as SanitizedUnicode,
)
from marshmallow_utils.schemas import IdentifierSchema as IdentifierSchema

from ...services.schema import (
    BaseVocabularySchema as BaseVocabularySchema,
    ContribVocabularyRelationSchema as ContribVocabularyRelationSchema,
    ModePIDFieldVocabularyMixin as ModePIDFieldVocabularyMixin,
    i18n_strings as i18n_strings,
)
from ..affiliations.config import affiliation_schemes as affiliation_schemes
from ..funders.schema import FunderRelationSchema as FunderRelationSchema
from ..subjects.schema import SubjectRelationSchema as SubjectRelationSchema
from .config import award_schemes as award_schemes

class AwardOrganizationRelationSchema(ContribVocabularyRelationSchema):
    class Meta:
        unknown: str

    ftf_name: str
    parent_field_name: str
    name: SanitizedUnicode
    organization: SanitizedUnicode
    scheme: SanitizedUnicode
    identifiers: IdentifierSet

    @validates_schema
    def validate_relation_schema(self, data: dict[str, str], **kwargs: Any) -> None: ...

class AwardSchema(BaseVocabularySchema, ModePIDFieldVocabularyMixin):
    identifiers: IdentifierSet
    number: SanitizedUnicode
    funder: Nested
    acronym: SanitizedUnicode
    program: SanitizedUnicode
    website: URL
    short_description: Dict
    subjects: List
    organizations: List
    start_date: ISODateString
    end_date: ISODateString
    id: SanitizedUnicode

class AwardRelationSchema(Schema):
    id: SanitizedUnicode
    number: SanitizedUnicode
    title: Dict
    identifiers: IdentifierSet
    acronym: SanitizedUnicode
    program: SanitizedUnicode

    @validates_schema
    def validate_data(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FundingRelationSchema(Schema):
    funder: Nested
    award: Nested
