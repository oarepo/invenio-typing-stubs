# Written by rpte-stubs. Put changes into stubs.toml, not here. 2184823044ca83f6
from flask_resources import MarshmallowSerializer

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
