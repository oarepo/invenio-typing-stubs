# Written by rpte-stubs. Put changes into stubs.toml, not here. 635a0dcaaf580f8f
from typing import Any

from marshmallow import Schema, pre_load
from marshmallow.fields import Field, List, Method
from marshmallow.schema import Schema as _Schema
from marshmallow.utils import _Missing
from werkzeug.datastructures.structures import ImmutableMultiDict

class MultiDictSchema(Schema):
    class Meta:
        unknown: str

    LIST_TYPES: list[type[List]]

    @classmethod
    def is_list_field(cls, field: Field) -> bool: ...
    @pre_load
    def flatten_multidict(self, data: ImmutableMultiDict, **kwargs: bool | None) -> dict[str, Any]: ...

class BaseListSchema(Schema):
    hits: Method
    aggregations: Method
    links: Method
    sortBy: Method
    object_schema_cls: type[_Schema]

    def __init__(self, object_schema_cls: type[_Schema] | None = None, **kwargs: dict[str, str]) -> None: ...
    def get_hits(self, obj_list: dict[str, Any]) -> dict[str, Any]: ...
    def get_aggs(self, obj_list: dict[str, Any]) -> dict[str, dict[str, Any]] | _Missing: ...
    def get_links(self, obj_list: dict[str, Any]) -> dict[str, str] | _Missing: ...
    def get_sorting_option(self, obj_list: dict[str, Any]) -> str | _Missing: ...

class BaseObjectSchema(Schema):
    object_key: str | None

    def dump(self, obj: dict[str, Any], **kwargs: bool) -> dict[str, Any]: ...
