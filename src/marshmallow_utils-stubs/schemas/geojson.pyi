# Written by rpte-stubs. Put changes into stubs.toml, not here. ee506189ac206ed3
from builtins import type as _type
from typing import Any

from geojson.geometry import Geometry, MultiPoint as _MultiPoint, Point as _Point, Polygon as _Polygon
from marshmallow import Schema
from marshmallow.fields import Constant, List
from marshmallow.validate import Validator
from marshmallow_oneofschema import OneOfSchema

class GeometryValidator(Validator):
    geometry_cls: _type[_MultiPoint | _Point | _Polygon]

    def __init__(self, geometry_cls: _type[Geometry]) -> None: ...
    def __call__(self, value: list[float]) -> list[float]: ...

class PointSchema(Schema):
    coordinates: List
    type: Constant

class MultiPointSchema(Schema):
    coordinates: List
    type: Constant

class PolygonSchema(Schema):
    coordinates: List
    type: Constant

class GeometryObjectSchema(OneOfSchema):
    type_schemas: dict[str, _type[MultiPointSchema | PointSchema | PolygonSchema]]

    def get_obj_type(self, obj: dict[str, Any]) -> str: ...
