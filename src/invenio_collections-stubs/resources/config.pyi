# Written by rpte-stubs. Put changes into stubs.toml, not here. b588b50968ba8a69
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import ResourceConfig, ResponseHandler
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import Field, Integer, String

type _Fields = Mapping[str, Field]

class CollectionsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    routes: dict[str, str]
    request_view_args: dict[str, Integer | String]
    request_extra_args: _Fields
    request_search_args: type[SearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]
