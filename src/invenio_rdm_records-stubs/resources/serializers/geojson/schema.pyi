# Written by rpte-stubs. Put changes into stubs.toml, not here. 854bed1cc0a4606c
from typing import Any

from marshmallow import Schema
from marshmallow.fields import Constant, Method

type _JSON = dict[str, Any]

class GeoJSONSchema(Schema):
    features: Method
    type: Constant

    def get_locations(self, obj: _JSON) -> list[dict[str, Any]]: ...
