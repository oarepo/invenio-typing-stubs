# Written by rpte-stubs. Put changes into stubs.toml, not here. 29de101e0bf3d4b6
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete

from .base import BaseSerializer as BaseSerializer

class SimpleSerializer(BaseSerializer):
    _encoder: Callable[..., Incomplete]

    def __init__(self, encoder: Callable[..., Incomplete]) -> None: ...
    def serialize_object(self, obj: dict[str, Any] | str, **kwargs: Incomplete) -> str: ...
    def serialize_object_list(self, obj_list: dict[str, Any], **kwargs: Incomplete) -> str: ...
