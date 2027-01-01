# Written by rpte-stubs. Put changes into stubs.toml, not here. ed944edcd60ec452
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import ResourceConfig
from flask_resources.parsers.body import RequestBodyParser
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import UUID, Boolean, Enum, Field, List, String
from werkzeug.wrappers.response import Response

type _Fields = Mapping[str, Field]

response_handlers: dict[str, ResponseHandler]
request_body_parsers: dict[str, RequestBodyParser]
error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class TasksResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_search_args: type[SearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    request_view_args: dict[str, String]
    response_handlers: dict[str, ResponseHandler]

class JobsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, UUID]
    request_search_args: type[JobsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RunsSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: Enum
    include_subtasks: Boolean

class JobsSearchRequestArgsSchema(SearchRequestArgsSchema):
    status: Boolean

class RunsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, UUID]
    request_search_args: type[RunsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class JobLogsSearchRequestArgsSchema(SearchRequestArgsSchema):
    search_after: List

class JobLogResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, Field]
    request_search_args: type[JobLogsSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]
