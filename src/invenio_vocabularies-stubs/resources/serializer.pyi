# Written by rpte-stubs. Put changes into stubs.toml, not here. 81212746554bae78
from functools import partial

from flask_resources import BaseListSchema as BaseListSchema, BaseObjectSchema as BaseObjectSchema
from invenio_i18n import get_locale as get_locale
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
