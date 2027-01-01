# Written by rpte-stubs. Put changes into stubs.toml, not here. 9eddc50f571ce58e
from flask_resources import MarshmallowSerializer

from .schema import BibTexSchema as BibTexSchema

class BibtexSerializer(MarshmallowSerializer):
    def __init__(self, **options: dict[str, bool]) -> None: ...
    @classmethod
    def bibtex_tostring(cls, record: str) -> str: ...
