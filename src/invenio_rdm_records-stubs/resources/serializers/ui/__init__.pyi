# Written by rpte-stubs. Put changes into stubs.toml, not here. 3a8dd33d0de048cf
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer

from .schema import UIRecordSchema as UIRecordSchema

class UIJSONSerializer(MarshmallowSerializer):
    def __init__(self) -> None: ...
