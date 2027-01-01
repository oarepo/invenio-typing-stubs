# Written by rpte-stubs. Put changes into stubs.toml, not here. f60f88bbe06172aa
from functools import partial

from flask_resources import BaseObjectSchema
from marshmallow.fields import Dict, List, String
from marshmallow_utils.fields.babel import BabelGettextDictField as _BabelGettextDictField

def current_default_locale() -> str: ...

L10NString: partial[_BabelGettextDictField]

class VocabularyL10NItemSchema(BaseObjectSchema):
    id: String
    title: _BabelGettextDictField
    description: _BabelGettextDictField
    props: Dict
    icon: String
    tags: List
