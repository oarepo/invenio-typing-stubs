# Written by rpte-stubs. Put changes into stubs.toml, not here. 229c50ab432e36fc
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import JSONSerializer as JSONSerializer

from .schema import (
    IIIFCanvasV2Schema as IIIFCanvasV2Schema,
    IIIFInfoV2Schema as IIIFInfoV2Schema,
    IIIFManifestV2Schema as IIIFManifestV2Schema,
    IIIFSequenceV2Schema as IIIFSequenceV2Schema,
)

type _JSON = dict[str, Any]

class IIIFInfoV2JSONSerializer(MarshmallowSerializer):
    def __init__(
        self, **options: dict[str, Any] | dict[str, bool | int] | Callable[..., Incomplete] | None
    ) -> None: ...

class IIIFSequenceV2JSONSerializer(MarshmallowSerializer):
    def __init__(
        self,
        **options: Callable[..., Incomplete]
        | dict[str, bool | int]
        | dict[str, Any]
        | list[Any]
        | str
        | int
        | float
        | bool
        | None,
    ) -> None: ...

class IIIFCanvasV2JSONSerializer(MarshmallowSerializer):
    def __init__(
        self, **options: dict[str, Any] | dict[str, bool | int] | Callable[..., Incomplete] | None
    ) -> None: ...

class IIIFManifestV2JSONSerializer(MarshmallowSerializer):
    def __init__(
        self, **options: _JSON | None | dict[str, Any] | Callable[..., Incomplete] | dict[str, bool | int]
    ) -> None: ...
