# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f14eed4b24065ae
from flask_resources import MarshmallowSerializer

from .schema import UIRecordSchema as UIRecordSchema

class UIJSONSerializer(MarshmallowSerializer):
    def __init__(self) -> None: ...
