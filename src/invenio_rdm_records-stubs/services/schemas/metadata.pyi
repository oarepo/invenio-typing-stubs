# Written by rpte-stubs. Put changes into stubs.toml, not here. 839a0d9564b4ef8f
from collections.abc import Callable
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_vocabularies.contrib.affiliations.schema import AffiliationRelationSchema as AffiliationRelationSchema
from invenio_vocabularies.contrib.awards.schema import AwardRelationSchema as AwardRelationSchema
from invenio_vocabularies.contrib.funders.schema import FunderRelationSchema as FunderRelationSchema
from invenio_vocabularies.contrib.subjects.schema import SubjectRelationSchema as SubjectRelationSchema
from invenio_vocabularies.services.schema import VocabularyRelationSchema as VocabularySchema
from marshmallow import Schema, post_load, validates, validates_schema
from marshmallow.fields import Dict, Float, List, Nested, String
from marshmallow.validate import URL, Length
from marshmallow_utils.fields.edtfdatestring import (
    EDTFDateString as _EDTFDateString,
    EDTFDateTimeString as _EDTFDateTimeString,
)
from marshmallow_utils.fields.identifier import (
    IdentifierSet as _IdentifierSet,
    IdentifierValueSet as _IdentifierValueSet,
)
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.schemas import IdentifierSchema

from .fields import SanitizedHTML as SanitizedHTML

record_personorg_schemes: dict[str, dict[str, Callable[[str], bool] | LazyString | str]]
record_identifiers_schemes: dict[str, dict[str, Callable[[str], bool | Match | None] | LazyString | str]]
record_related_identifiers_schemes: dict[str, dict[str, Callable[[str], bool | Match | None] | LazyString | str]]
record_location_schemes: dict[str, dict[str, Callable[[str], bool] | LazyString]]

def _not_blank(error_msg: LazyString) -> Length: ...
def _valid_url(error_msg: LazyString) -> URL: ...
def locale_validation(value: dict[str, str], field_name: str) -> None: ...

class PersonOrOrganizationSchema(Schema):
    NAMES: list[str]
    type: _SanitizedUnicode
    name: _SanitizedUnicode
    given_name: _SanitizedUnicode
    family_name: _SanitizedUnicode
    identifiers: _IdentifierSet

    @validates_schema
    def validate_names(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @post_load
    def update_names(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

def validate_affiliations_data(data: dict[str, Any]) -> None: ...

class CreatorSchema(Schema):
    person_or_org: Nested
    role: Nested
    affiliations: List

    @validates_schema
    def validate_affiliations(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class ContributorSchema(Schema):
    person_or_org: Nested
    role: Nested
    affiliations: List

    @validates_schema
    def validate_affiliations(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class TitleSchema(Schema):
    title: _SanitizedUnicode
    type: Nested
    lang: Nested

class DescriptionSchema(Schema):
    description: SanitizedHTML
    type: Nested
    lang: Nested

def _is_uri(uri: str) -> bool: ...

class PropsSchema(Schema):
    url: _SanitizedUnicode
    scheme: _SanitizedUnicode

class RightsSchema(Schema):
    id: _SanitizedUnicode
    title: Dict
    description: Dict
    icon: String
    props: Nested
    link: _SanitizedUnicode

    @validates("title")
    def validate_title(self, value: dict[str, str]) -> None: ...
    @validates("description")
    def validate_description(self, value: dict[str, str]) -> None: ...
    @validates_schema
    def validate_rights(self, data: dict[str, str], **kwargs: Any) -> None: ...

class DateSchema(Schema):
    date: _EDTFDateTimeString
    type: Nested
    description: _SanitizedUnicode

class RelatedIdentifierSchema(IdentifierSchema):
    def __init__(self, **kwargs: Any) -> None: ...

    relation_type: Nested
    resource_type: Nested

    @validates_schema
    def validate_related_identifier(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FundingSchema(Schema):
    funder: Nested
    award: Nested

class ReferenceSchema(IdentifierSchema):
    def __init__(self, **kwargs: Any) -> None: ...

    reference: _SanitizedUnicode

class PointSchema(Schema):
    lat: Float
    lon: Float

class LocationSchema(Schema):
    geometry: Nested
    place: _SanitizedUnicode
    identifiers: List
    description: _SanitizedUnicode

    @validates_schema
    def validate_data(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FeatureSchema(Schema):
    features: List

class MetadataSchema(Schema):
    resource_type: Nested
    creators: List
    title: _SanitizedUnicode
    additional_titles: List
    publisher: _SanitizedUnicode
    publication_date: _EDTFDateString
    subjects: List
    contributors: List
    dates: List
    languages: List
    identifiers: _IdentifierValueSet
    related_identifiers: List
    sizes: List
    formats: List
    version: _SanitizedUnicode
    rights: List
    copyright: SanitizedHTML
    description: SanitizedHTML
    additional_descriptions: List
    locations: Nested
    funding: List
    references: List
