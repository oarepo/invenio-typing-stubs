# Written by rpte-stubs. Put changes into stubs.toml, not here. 6befc2d30b9f8cfc
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer

from .schema import GeoJSONSchema as GeoJSONSchema

class GeoJSONSerializer(MarshmallowSerializer):
    def __init__(self, **options: dict[str, bool | int]) -> None: ...
