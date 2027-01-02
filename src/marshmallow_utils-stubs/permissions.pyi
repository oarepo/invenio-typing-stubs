# Written by rpte-stubs. Put changes into stubs.toml, not here. 0ad7bb23c0a33aa9
from collections.abc import Mapping
from typing import Any

from marshmallow import post_dump, pre_load

from .context import context_schema as context_schema

class FieldPermissionError(Exception): ...

class FieldPermissionsMixin:
    field_load_permissions: Mapping[str, str]
    field_dump_permissions: Mapping[str, str]
    default_load_action: str | None
    default_dump_action: str | None

    @pre_load
    def _permissions_filter_load(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @post_dump
    def _permissions_filter_dump(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
