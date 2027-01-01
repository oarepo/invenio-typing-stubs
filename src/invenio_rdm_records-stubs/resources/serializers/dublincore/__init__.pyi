# Written by rpte-stubs. Put changes into stubs.toml, not here. 7cefe8a0b91a6c9b
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer

from ....contrib.journal.processors import JournalDublinCoreDumper as JournalDublinCoreDumper
from ....contrib.meeting.processors import MeetingDublinCoreDumper as MeetingDublinCoreDumper
from .schema import DublinCoreSchema as DublinCoreSchema

class DublinCoreJSONSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...

class DublinCoreXMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
