# Written by rpte-stubs. Put changes into stubs.toml, not here. f71cdbb1b3a6273a
from typing import Any

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer

from ....contrib.imprint.processors import ImprintMarcXMLDumper as ImprintMarcXMLDumper
from ....contrib.journal.processors import JournalMarcXMLDumper as JournalMarcXMLDumper
from .schema import MARCXMLSchema as MARCXMLSchema

class MARCXMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Incomplete) -> None: ...
    @classmethod
    def marcxml_tostring(cls, record: dict[str, Any]) -> str: ...
