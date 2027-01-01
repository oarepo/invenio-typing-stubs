# Written by rpte-stubs. Put changes into stubs.toml, not here. 31b461daa54e1052
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import SimpleSerializer as SimpleSerializer

from .schema import BibTexSchema as BibTexSchema

class BibtexSerializer(MarshmallowSerializer):
    def __init__(self, **options: dict[str, bool]) -> None: ...
    @classmethod
    def bibtex_tostring(cls, record: str) -> str: ...
