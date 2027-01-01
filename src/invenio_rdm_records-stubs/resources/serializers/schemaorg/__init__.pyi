# Written by rpte-stubs. Put changes into stubs.toml, not here. 29e64b6b40ef7ab8
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer

from ....contrib.journal.processors import JournalSchemaorgDumper as JournalSchemaorgDumper
from .schema import SchemaorgSchema as SchemaorgSchema

class SchemaorgJSONLDSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
