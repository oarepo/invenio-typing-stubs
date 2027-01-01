# Written by rpte-stubs. Put changes into stubs.toml, not here. 8ae905314b9b0fd8
from collections.abc import Callable
from typing import Any

from flask_resources import MarshmallowSerializer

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
