# Written by rpte-stubs. Put changes into stubs.toml, not here. 52a1a6966cd83cb7
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any, NoReturn

from _typeshed import Incomplete
from flask.wrappers import Response as _Response
from flask_cors import cross_origin
from flask_resources import Resource, ResourceConfig, ResponseHandler, response_handler
from invenio_rdm_records.services.iiif.service import IIIFService
from invenio_records_resources.resources.errors import ErrorHandlersMixin
from invenio_records_resources.resources.records.resource import request_headers, request_read_args
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.records.results import RecordItem
from marshmallow.fields import DateTime, String
from werkzeug.utils import cached_property

from .serializers import (
    IIIFCanvasV2JSONSerializer,
    IIIFInfoV2JSONSerializer,
    IIIFManifestV2JSONSerializer,
    IIIFSequenceV2JSONSerializer,
)

type _JSON = dict[str, Any]

class IIIFResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: dict[str, String]
    request_read_args: dict[str, String]
    request_headers: dict[str, DateTime]
    response_handler: dict[str, ResponseHandler]
    supported_formats: FromConfig
    proxy_cls: FromConfig
    error_handlers: dict[type[Exception], Callable[..., Any]]

def with_iiif_content_negotiation(
    serializer: type[
        IIIFCanvasV2JSONSerializer
        | IIIFInfoV2JSONSerializer
        | IIIFManifestV2JSONSerializer
        | IIIFSequenceV2JSONSerializer
    ],
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...

iiif_request_view_args: Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]

class IIIFResource(ErrorHandlersMixin, Resource):
    service: IIIFService
    config: IIIFResourceConfig  # type: ignore

    def __init__(self, config: IIIFResourceConfig, service: IIIFService) -> None: ...
    @cached_property
    def proxy(self) -> IIIFProxy | None: ...
    @staticmethod
    def proxy_pass(
        f: Callable[..., tuple[dict[str, Any], int] | _Response],
    ) -> Callable[..., tuple[dict[str, Any], int] | _Response | tuple[_Response, int]]: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def _get_record_with_files(self) -> RecordItem: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def manifest(self) -> tuple[dict[str, Any], int]: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def sequence(self) -> tuple[dict[str, Any], int]: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def canvas(self) -> tuple[dict[str, Any], int]: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def base(self) -> NoReturn: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def info(self) -> tuple[dict[str, Any], int]: ...
    @cross_origin(origin="*", methods=["GET"])
    @proxy_pass.__func__
    def image_api(self) -> _Response: ...

class IIIFProxy(ABC):
    def should_proxy(self) -> bool: ...
    @abstractmethod
    def proxy_request(self) -> _Response | None: ...
    def __call__(self) -> _Response | None: ...

class IIPServerProxy(IIIFProxy):
    @property
    def server_url(self) -> str | None: ...
    def proxy_request(self) -> _Response | None: ...
    def _rewrite_url(self) -> str: ...
