# Written by rpte-stubs. Put changes into stubs.toml, not here. 4be21a12c0d7ce7c
from typing import Any

from invenio_i18n import lazy_gettext as _
from marshmallow.fields import Field
from marshmallow.schema import Schema
from marshmallow_utils import fields as invenio_fields
from marshmallow_utils.fields import EDTFDateString as EDTFDateString, EDTFDateTimeString as EDTFDateTimeString

custom_mapping: dict[type[Field], str]

def find_type_in_mapping(field_type: type[Field], custom_mapping: dict[type[Field], str]) -> str: ...
def jsonify_schema(schema: Schema) -> dict[str, dict[str, Any]]: ...
