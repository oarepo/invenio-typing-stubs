# Written by rpte-stubs. Put changes into stubs.toml, not here. 59523020d37517d9
from collections.abc import Callable
from typing import Any

from marshmallow.fields import Boolean, Dict, Field, Float, Integer, List, Method, Nested, String
from marshmallow.schema import Schema as _Schema
from marshmallow_utils.fields.isodate import ISODateString
from marshmallow_utils.fields.links import Links
from marshmallow_utils.fields.tzdatetime import TZDateTime
from marshmallow_utils.schemas.identifier import IdentifierSchema

def dump_empty(
    schema_or_field: Callable[[], _Schema | type[_Schema] | dict[str, Field]]
    | Boolean
    | Dict
    | Float
    | Integer
    | List
    | Method
    | Nested
    | String
    | ISODateString
    | Links
    | TZDateTime
    | IdentifierSchema
    | type[_Schema],
) -> dict[str, Any] | list[dict[str, Any] | None] | None: ...
