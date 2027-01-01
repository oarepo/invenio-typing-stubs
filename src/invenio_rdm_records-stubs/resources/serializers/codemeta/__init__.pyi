# Written by rpte-stubs. Put changes into stubs.toml, not here. 188f138339ac9af6
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer
from invenio_rdm_records.contrib.codemeta.processors import CodemetaDumper as CodemetaDumper

from .schema import CodemetaSchema as CodemetaSchema

class CodemetaSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
