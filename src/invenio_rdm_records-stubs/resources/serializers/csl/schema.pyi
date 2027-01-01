# Written by rpte-stubs. Put changes into stubs.toml, not here. 18d35bca90728573
from typing import Any

from flask_resources.serializers import BaseSerializerSchema as BaseSerializerSchema
from invenio_records.dictutils import dict_lookup as dict_lookup
from marshmallow import Schema, pre_dump
from marshmallow.fields import List, Method, String
from marshmallow.utils import _Missing
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.strippedhtml import StrippedHTML as _StrippedHTML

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
    id_: _SanitizedUnicode
    type_: Method
    title: _SanitizedUnicode
    abstract: _StrippedHTML
    author: List
    issued: Method
    language: Method
    version: _SanitizedUnicode
    doi: Method
    isbn: Method
    issn: Method
    publisher: _SanitizedUnicode

    def get_type(self, obj: _JSON) -> str: ...
    def get_issued(self, obj: _JSON) -> dict[str, list[list[str]]]: ...
    def get_language(self, obj: _JSON) -> _Missing | str: ...
    def get_isbn(self, obj: _JSON) -> _Missing: ...
    def get_issn(self, obj: _JSON) -> _Missing: ...
