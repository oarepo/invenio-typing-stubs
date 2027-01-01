# Written by rpte-stubs. Put changes into stubs.toml, not here. da606b963f6a1376
from typing import Any

from flask_resources import JSONDeserializer

from ..errors import DeserializerError as DeserializerError
from .schema import ROCrateSchema as ROCrateSchema

class ROCrateJSONDeserializer(JSONDeserializer):
    schema: type[ROCrateSchema]

    def __init__(self, schema: type[ROCrateSchema] = ...) -> None: ...
    def deserialize(self, data: bytes) -> dict[str, dict[str, Any]]: ...
    @staticmethod
    def _dereference(data: list) -> dict[str, Any]: ...
