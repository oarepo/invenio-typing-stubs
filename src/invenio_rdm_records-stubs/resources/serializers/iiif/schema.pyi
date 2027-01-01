# Written by rpte-stubs. Put changes into stubs.toml, not here. da01ad3b75e19c14
from collections.abc import Callable
from typing import Any

from flask_babel.speaklater import LazyString
from marshmallow import Schema, fields, post_dump
from marshmallow.fields import Constant, Integer, Method, String
from marshmallow.utils import _Missing

type _JSON = dict[str, Any]

class SelfList(fields.List):
    def get_value(
        self,
        obj: dict[str, Any],
        attr: str,
        accessor: Callable[[Any, str, Any], Any] | None = None,
        default: _Missing = ...,
    ) -> list[dict[str, Any]]: ...

class SelfNested(fields.Nested):
    def get_value(
        self,
        obj: dict[str, Any],
        attr: str,
        accessor: Callable[[Any, str, Any], Any] | None = None,
        default: _Missing = ...,
    ) -> dict[str, Any]: ...

class IIIFInfoV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    protocol: Constant
    profile: Constant
    tiles: Constant
    width: Integer
    height: Integer

class IIIFImageServiceV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

class IIIFImageResourceV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    format: String
    width: Integer
    height: Integer
    service: SelfNested

class IIIFImageV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    motivation: Constant
    resource: SelfNested
    on: String

class IIIFCanvasV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    label: String
    height: Integer
    width: Integer
    images: SelfList

class ListIIIFFilesAttribute(fields.List):
    def get_value(self, obj: dict[str, Any], *args: Any, **kwargs: Any) -> list[dict[str, Any]]: ...

class IIIFSequenceV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    label: Constant
    viewingDirection: Constant
    viewingHint: Constant
    canvases: ListIIIFFilesAttribute

class IIIFManifestV2Schema(Schema):
    class Meta:
        include: dict[str, Constant | String]

    label: String
    metadata: Method
    description: String
    license: Method
    sequences: SelfList

    def get_license(self, obj: _JSON) -> _Missing: ...
    def get_metadata(self, obj: _JSON) -> list[dict[str, LazyString | str]]: ...
    @post_dump
    def sortcanvases(self, manifest: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...
