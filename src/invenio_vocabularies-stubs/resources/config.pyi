# Written by rpte-stubs. Put changes into stubs.toml, not here. fd690003074a7a3c
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import ResourceConfig, ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import Boolean, Field, String

type _Fields = Mapping[str, Field]

class VocabularySearchRequestArgsSchema(SearchRequestArgsSchema):
    tags: String
    active: Boolean
    status: Boolean

class VocabulariesResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[VocabularySearchRequestArgsSchema]
    response_handlers: dict[str, ResponseHandler]

class VocabularyTypeResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, type[String]]
    request_search_args: type[VocabularySearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]
