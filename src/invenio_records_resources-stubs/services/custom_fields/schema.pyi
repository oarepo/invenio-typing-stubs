# Written by rpte-stubs. Put changes into stubs.toml, not here. e4fbd7fd8edb316c
from typing import Any

from marshmallow import Schema
from marshmallow.fields import List, Nested
from marshmallow.schema import Schema as _Schema
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode

class CustomFieldsSchema(Schema):
    field_property_name: str
    fields: dict[str, List | Nested | SanitizedUnicode]
    _schema: _Schema

    def __init__(self, fields_var: str, *args: Any, **kwargs: Any) -> None: ...
    def _serialize(self, obj: Any, **kwargs: Any) -> dict[str, dict[str, Any]]: ...
    def _deserialize(self, data: Any, **kwargs: Any) -> dict[str, Any]: ...

class CustomFieldsSchemaUI(CustomFieldsSchema):
    field_property_name: str
