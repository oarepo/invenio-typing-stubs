# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d00ff13f87d5f97
from typing import Any

import idutils as idutils
from flask_resources.serializers import BaseSerializerSchema as BaseSerializerSchema
from invenio_base import invenio_url_for as invenio_url_for
from invenio_i18n import get_locale as get_locale
from invenio_records.dictutils import dict_lookup as dict_lookup
from marshmallow.fields import Constant, Method
from marshmallow.utils import _Missing
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict

from ..schemas import CommonFieldsMixin as CommonFieldsMixin
from ..ui.schema import current_default_locale as current_default_locale
from ..utils import get_vocabulary_props as get_vocabulary_props

type _JSON = dict[str, Any]

class DublinCoreSchema(BaseSerializerSchema, CommonFieldsMixin):
    contributors: Method
    titles: Method
    creators: Method
    identifiers: Method
    relations: Method
    rights: Method
    dates: Method
    subjects: Method
    descriptions: Method
    publishers: Method
    types: Method
    sources: Constant
    languages: Method
    locations: Method
    formats: Method

    def _transform_identifier(self, identifier: str, scheme: str) -> str: ...
    def get_identifiers(self, obj: _JSON) -> list[str]: ...
    def get_relations(self, obj: _JSON) -> list[str] | _Missing: ...
    def get_rights(self, obj: _JSON) -> list[str]: ...
    def get_dates(self, obj: _JSON) -> list[str]: ...
    def get_descriptions(self, obj: _JSON) -> list[str]: ...
    def get_subjects(self, obj: _JSON) -> list[str] | _Missing: ...
    def get_types(self, obj: _JSON) -> list[str]: ...
    def get_languages(self, obj: _JSON) -> list[str] | _Missing: ...
    def get_formats(self, obj: _JSON) -> list[str] | _Missing: ...
