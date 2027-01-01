# Written by rpte-stubs. Put changes into stubs.toml, not here. 7a40ddd74133a06e
from abc import abstractmethod
from typing import Any

from invenio_records_resources.services.custom_fields.base import BaseCF
from opensearch_dsl.index import Index

type _JSON = dict[str, Any]

class Mapping:
    @abstractmethod
    def to_dict(self) -> _JSON: ...
    @classmethod
    def properties_for_fields(
        cls, given_fields_name: tuple[str, ...], available_fields: list[BaseCF]
    ) -> dict[str, dict[str, Any]]: ...
    @classmethod
    def field_exists(cls, field_name: str, index: Index) -> bool: ...

class KeywordMapping(Mapping):
    def to_dict(self) -> _JSON: ...

class TextMapping(Mapping):
    _use_as_filter: bool

    def __init__(self, use_as_filter: bool = False) -> None: ...
    def to_dict(self) -> _JSON: ...

class EDTFMapping(Mapping):
    def to_dict(self) -> _JSON: ...

class ISODateMapping(Mapping):
    def to_dict(self) -> _JSON: ...

class BooleanMapping(Mapping):
    def to_dict(self) -> _JSON: ...

class IntegerMapping(Mapping):
    def to_dict(self) -> _JSON: ...

class DoubleMapping(Mapping):
    def to_dict(self) -> _JSON: ...
