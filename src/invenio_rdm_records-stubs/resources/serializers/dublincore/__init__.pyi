# Written by rpte-stubs. Put changes into stubs.toml, not here. ad039e94a122f92b
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer, SimpleSerializer as SimpleSerializer

from ....contrib.journal.processors import JournalDublinCoreDumper as JournalDublinCoreDumper
from ....contrib.meeting.processors import MeetingDublinCoreDumper as MeetingDublinCoreDumper
from .schema import DublinCoreSchema as DublinCoreSchema

class DublinCoreJSONSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...

class DublinCoreXMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
