# Written by rpte-stubs. Put changes into stubs.toml, not here. 5d8db1be5d4c194b
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer, SimpleSerializer as SimpleSerializer

from .schema import (
    FAIRSignpostingProfileLvl2Schema as FAIRSignpostingProfileLvl2Schema,
    LandingPageLvl1Schema as LandingPageLvl1Schema,
)

class FAIRSignpostingProfileLvl1Serializer(MarshmallowSerializer):
    def __init__(self) -> None: ...
    @classmethod
    def fair_signposting_tostring(cls, record: dict[str, list[dict[str, str]]]) -> str: ...

class FAIRSignpostingProfileLvl2Serializer(MarshmallowSerializer):
    def __init__(self) -> None: ...
