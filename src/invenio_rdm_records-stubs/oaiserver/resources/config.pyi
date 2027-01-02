# Written by rpte-stubs. Put changes into stubs.toml, not here. cdb5c71dd1a93135
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    ResourceConfig as ResourceConfig,
    create_error_handler as create_error_handler,
)
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import Boolean, Field, Integer, String
from werkzeug.wrappers.response import Response

from ..services.errors import (
    OAIPMHError as OAIPMHError,
    OAIPMHSetDoesNotExistError as OAIPMHSetDoesNotExistError,
    OAIPMHSetIDDoesNotExistError as OAIPMHSetIDDoesNotExistError,
)

type _Fields = Mapping[str, Field]

oaipmh_error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class OAIPMHServerSearchRequestArgsSchema(SearchRequestArgsSchema):
    managed: Boolean
    sort_direction: String

class OAIPMHServerResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, Integer]
    request_search_args: type[OAIPMHServerSearchRequestArgsSchema]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
