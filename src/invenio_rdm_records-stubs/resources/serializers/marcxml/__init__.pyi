# Written by rpte-stubs. Put changes into stubs.toml, not here. b0e9fa4416a1c8c3
from typing import Any

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import SimpleSerializer as SimpleSerializer

from ....contrib.imprint.processors import ImprintMarcXMLDumper as ImprintMarcXMLDumper
from ....contrib.journal.processors import JournalMarcXMLDumper as JournalMarcXMLDumper
from .schema import MARCXMLSchema as MARCXMLSchema

class MARCXMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Incomplete) -> None: ...
    @classmethod
    def marcxml_tostring(cls, record: dict[str, Any]) -> str: ...
