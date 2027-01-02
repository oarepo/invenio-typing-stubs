# Written by rpte-stubs. Put changes into stubs.toml, not here. f511e66d26c4838d
from typing import Any

from flask_resources.serializers import BaseSerializerSchema as BaseSerializerSchema
from invenio_records.dictutils import dict_lookup as dict_lookup
from marshmallow import Schema, pre_dump
from marshmallow.fields import List, Method, String
from marshmallow.utils import _Missing
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode, StrippedHTML as StrippedHTML

from ..schemas import CommonFieldsMixin as CommonFieldsMixin
from ..utils import get_vocabulary_props as get_vocabulary_props

type _JSON = dict[str, Any]

class CSLCreatorSchema(Schema):
    family: String
    given: String

    @pre_dump
    def update_names(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

def add_if_not_none(year: str, month: str | None, day: str | None) -> list[str]: ...

class CSLJSONSchema(BaseSerializerSchema, CommonFieldsMixin):
    id_: SanitizedUnicode
    type_: Method
    title: SanitizedUnicode
    abstract: StrippedHTML
    author: List
    issued: Method
    language: Method
    version: SanitizedUnicode
    doi: Method
    isbn: Method
    issn: Method
    publisher: SanitizedUnicode

    def get_type(self, obj: _JSON) -> str: ...
    def get_issued(self, obj: _JSON) -> dict[str, list[list[str]]]: ...
    def get_language(self, obj: _JSON) -> _Missing | str: ...
    def get_isbn(self, obj: _JSON) -> _Missing: ...
    def get_issn(self, obj: _JSON) -> _Missing: ...
