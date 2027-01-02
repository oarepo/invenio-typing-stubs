# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f89ce1a25ad4548
from functools import partial

from flask_resources import BaseListSchema as BaseListSchema, BaseObjectSchema as BaseObjectSchema
from invenio_i18n import get_locale as get_locale
from marshmallow.fields import Dict, List, String
from marshmallow_utils.fields import BabelGettextDictField as BabelGettextDictField

def current_default_locale() -> str: ...

L10NString: partial[BabelGettextDictField]

class VocabularyL10NItemSchema(BaseObjectSchema):
    id: String
    title: BabelGettextDictField
    description: BabelGettextDictField
    props: Dict
    icon: String
    tags: List
