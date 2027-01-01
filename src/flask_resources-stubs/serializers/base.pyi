# Written by rpte-stubs. Put changes into stubs.toml, not here. f589fc0617b52730
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_resources.parsers.schema import BaseListSchema
from marshmallow import Schema, post_dump, pre_dump
from marshmallow.schema import Schema as _Schema

type _JSON = dict[str, Any]

class BaseSerializer(ABC):
    @abstractmethod
    def serialize_object(self, obj: Incomplete) -> Incomplete: ...
    def serialize_object_list(self, obj_list: Incomplete) -> Incomplete: ...

class MarshmallowSerializer(BaseSerializer):
    format_serializer: BaseSerializer
    object_schema: _Schema
    list_schema: BaseListSchema | None

    def __init__(
        self,
        format_serializer_cls: type[BaseSerializer],
        object_schema_cls: type[_Schema],
        list_schema_cls: type[BaseListSchema] | None = None,
        schema_context: _JSON | None = None,
        schema_kwargs: dict[str, Any] | None = None,
        **serializer_options: Callable[..., Incomplete] | dict[str, bool | int],
    ) -> None: ...
    def dump_obj(self, obj: dict | dict[str, Any]) -> dict[str, Any] | str: ...
    def dump_list(self, obj_list: _JSON | list[_JSON]) -> _JSON | list[_JSON]: ...
    def serialize_object(self, obj: dict[str, Any]) -> str: ...
    def serialize_object_list(self, obj_list: _JSON | list[_JSON]) -> str: ...

class DumperMixin:
    def post_dump(self, data: Incomplete, original: Incomplete | None = None, **kwargs: Incomplete) -> Incomplete: ...
    def pre_dump(
        self, data: dict | dict[str, Any], original: Incomplete | None = None, **kwargs: Incomplete
    ) -> dict | dict[str, Any]: ...

class BaseSerializerSchema(Schema):
    dumpers: list[DumperMixin]

    def __init__(self, dumpers: list[DumperMixin] | None = None, **kwargs: Incomplete) -> None: ...
    @post_dump(pass_original=True)
    def post_dump_pipeline(
        self, data: dict[str, Any] | str, original: dict | dict[str, Any], many: bool, **kwargs: Incomplete
    ) -> dict[str, Any] | str: ...
    @pre_dump
    def pre_dump_pipeline(
        self, data: dict | dict[str, Any], many: bool, **kwargs: Incomplete
    ) -> dict | dict[str, Any]: ...
