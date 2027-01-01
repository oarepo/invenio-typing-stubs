# Written by rpte-stubs. Put changes into stubs.toml, not here. ca52a21c3133baa4
from invenio_vocabularies.resources import L10NString as L10NString
from marshmallow import Schema
from marshmallow.fields import Dict, List, String
from marshmallow_utils.fields.babel import BabelGettextDictField

class IdentifierSchema(Schema):
    identifier: String
    scheme: String

class FunderL10NItemSchema(Schema):
    id: String
    title: BabelGettextDictField
    description: BabelGettextDictField
    props: Dict
    name: String
    country: String
    country_name: String
    identifiers: List
