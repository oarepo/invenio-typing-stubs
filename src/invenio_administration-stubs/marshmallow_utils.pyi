# Written by rpte-stubs. Put changes into stubs.toml, not here. 79b8b5460e96b737
from typing import Any

from marshmallow.fields import Field
from marshmallow.schema import Schema

custom_mapping: dict[type[Field], str]

def find_type_in_mapping(field_type: type[Field], custom_mapping: dict[type[Field], str]) -> str: ...
def jsonify_schema(schema: Schema) -> dict[str, dict[str, Any]]: ...
