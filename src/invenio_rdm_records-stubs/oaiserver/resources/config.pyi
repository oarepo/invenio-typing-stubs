# Written by rpte-stubs. Put changes into stubs.toml, not here. 5f2bcb5ffd78da3a
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import ResourceConfig
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import Boolean, Field, Integer, String
from werkzeug.wrappers.response import Response

type _Fields = Mapping[str, Field]

oaipmh_error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class OAIPMHServerSearchRequestArgsSchema(SearchRequestArgsSchema):
    managed: Boolean
    sort_direction: String

class OAIPMHServerResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: dict[str, Integer]
    request_search_args: type[OAIPMHServerSearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]
