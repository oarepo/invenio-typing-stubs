# Written by rpte-stubs. Put changes into stubs.toml, not here. d56e7cb0304cf511
from collections.abc import Callable
from typing import Any

from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer, SimpleSerializer as SimpleSerializer

from ....contrib.journal.processors import JournalDataciteDumper as JournalDataciteDumper
from .schema import DataCite43Schema as DataCite43Schema, DataCite45Schema as DataCite45Schema

class DataCite43JSONSerializer(MarshmallowSerializer):
    def __init__(self, is_parent: bool = False, **options: dict[str, bool | int]) -> None: ...

class DataCite43XMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[[dict[str, Any]], str]) -> None: ...

class DataCite45JSONSerializer(MarshmallowSerializer):
    def __init__(self, is_parent: bool = False, **options: dict[str, bool | int]) -> None: ...

class DataCite45XMLSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[[dict[str, Any]], str]) -> None: ...
