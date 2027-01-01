# Written by rpte-stubs. Put changes into stubs.toml, not here. af7cec7bd71196c3
from flask_resources import MarshmallowSerializer

from .schema import GeoJSONSchema as GeoJSONSchema

class GeoJSONSerializer(MarshmallowSerializer):
    def __init__(self, **options: dict[str, bool | int]) -> None: ...
