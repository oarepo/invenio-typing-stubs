# Written by rpte-stubs. Put changes into stubs.toml, not here. e1ae31d91f7bac3f
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    ResourceConfig as ResourceConfig,
    create_error_handler as create_error_handler,
)
from flask_resources.parsers.body import RequestBodyParser
from flask_resources.responses import ResponseHandler
from invenio_jobs.models import RunStatusEnum as RunStatusEnum
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import UUID, Boolean, Enum, Field, List, String
from werkzeug.wrappers.response import Response

from ..services import errors as errors

type _Fields = Mapping[str, Field]

response_handlers: dict[str, ResponseHandler]
request_body_parsers: dict[str, RequestBodyParser]
error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class TasksResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_search_args: type[SearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    request_view_args: dict[str, String]
    response_handlers: Mapping[str, ResponseHandler]

class JobsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, UUID]
    request_search_args: type[JobsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RunsSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: Enum
    include_subtasks: Boolean

class JobsSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: Boolean

class RunsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, UUID]
    request_search_args: type[RunsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class JobLogsSearchRequestArgsSchema(SearchRequestArgsSchema):
    search_after: List

class JobLogResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, Field]
    request_search_args: type[JobLogsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
