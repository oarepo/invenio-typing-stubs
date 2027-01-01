# Written by rpte-stubs. Put changes into stubs.toml, not here. 68df467b3de63f35
from invenio_vocabularies.resources import L10NString as L10NString
from marshmallow import Schema
from marshmallow.fields import List, Nested, String
from marshmallow_utils.fields.babel import BabelGettextDictField

from ..subjects.schema import SubjectRelationSchema as SubjectRelationSchema
from .schema import AwardOrganizationRelationSchema as AwardOrganizationRelationSchema

class IdentifierSchema(Schema):
    identifier: String
    scheme: String

class FunderRelationSchema(Schema):
    name: String
    id: String

class AwardL10NItemSchema(Schema):
    id: String
    title: BabelGettextDictField
    description: BabelGettextDictField
    number: String
    acronym: String
    program: String
    short_description: BabelGettextDictField
    website: String
    funder: Nested
    subjects: List
    identifiers: List
    organizations: List
