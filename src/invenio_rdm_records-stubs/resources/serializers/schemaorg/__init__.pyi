# Written by rpte-stubs. Put changes into stubs.toml, not here. 35a04fbd0565d247
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer

from ....contrib.journal.processors import JournalSchemaorgDumper as JournalSchemaorgDumper
from .schema import SchemaorgSchema as SchemaorgSchema

class SchemaorgJSONLDSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
