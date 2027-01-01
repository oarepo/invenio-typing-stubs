# Written by rpte-stubs. Put changes into stubs.toml, not here. 088c1a9398acfebd
from typing import Any
from uuid import UUID

from marshmallow.fields import Field
from marshmallow.schema import Schema
from werkzeug.datastructures.structures import ImmutableMultiDict

from .schema import MultiDictSchema as MultiDictSchema

class RequestParser:
    _unknown: str
    _schema: type[Schema]

    def __init__(self, schema_or_dict: dict[str, Field] | type[Schema], location: str, unknown: str = ...) -> None: ...
    @property
    def location(self) -> str: ...
    @property
    def default_schema_cls(self) -> type[Schema]: ...
    def schema_from_dict(self, schema_dict: dict[str, Field]) -> type[Schema]: ...
    @property
    def schema(self) -> Schema: ...
    def load_data(self) -> dict[str, int | str | UUID] | ImmutableMultiDict: ...
    def parse(self) -> dict[str, Any]: ...
