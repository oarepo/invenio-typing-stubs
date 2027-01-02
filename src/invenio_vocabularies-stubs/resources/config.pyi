# Written by rpte-stubs. Put changes into stubs.toml, not here. 2fd4f40f18948181
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    BaseListSchema as BaseListSchema,
    HTTPJSONException as HTTPJSONException,
    JSONSerializer as JSONSerializer,
    MarshmallowSerializer as MarshmallowSerializer,
    ResourceConfig as ResourceConfig,
    ResponseHandler as ResponseHandler,
    create_error_handler as create_error_handler,
)
from invenio_records_resources.resources import (
    RecordResource as RecordResource,
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchema
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import Boolean, Field, String

from .serializer import VocabularyL10NItemSchema as VocabularyL10NItemSchema

type _Fields = Mapping[str, Field]

class VocabularySearchRequestArgsSchema(SearchRequestArgsSchema):
    tags: String
    active: Boolean
    status: Boolean

class VocabulariesResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[VocabularySearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]

class VocabularyTypeResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, type[String]]
    request_search_args: type[VocabularySearchRequestArgsSchema]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
