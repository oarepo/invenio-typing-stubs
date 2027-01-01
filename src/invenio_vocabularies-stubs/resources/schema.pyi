# Written by rpte-stubs. Put changes into stubs.toml, not here. 2265f84d8eb5d9cc
from invenio_vocabularies.resources.serializer import L10NString as L10NString
from marshmallow import Schema
from marshmallow.fields import String
from marshmallow_utils.fields.babel import BabelGettextDictField

class VocabularyL10Schema(Schema):
    id: String
    title: BabelGettextDictField
