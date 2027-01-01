# Written by rpte-stubs. Put changes into stubs.toml, not here. 4976fe740f85eba8
from typing import Any

from flask_resources import JSONDeserializer as JSONDeserializer
from invenio_i18n import lazy_gettext as _

from ..errors import DeserializerError as DeserializerError
from .schema import ROCrateSchema as ROCrateSchema

class ROCrateJSONDeserializer(JSONDeserializer):
    schema: type[ROCrateSchema]

    def __init__(self, schema: type[ROCrateSchema] = ...) -> None: ...
    def deserialize(self, data: bytes) -> dict[str, dict[str, Any]]: ...
    @staticmethod
    def _dereference(data: list) -> dict[str, Any]: ...
