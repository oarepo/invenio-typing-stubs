# Written by rpte-stubs. Put changes into stubs.toml, not here. a8feeee9184a75e5
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import RequestBodyParser, ResourceConfig, ResponseHandler
from invenio_communities.communities.resources.args import CommunitiesSearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin
from marshmallow.fields import UUID, Field

type _Fields = Mapping[str, Field]

json_response_handler: ResponseHandler

class SubCommunityResourceConfig(ConfiguratorMixin, ResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: dict[str, UUID]
    request_read_args: _Fields
    request_extra_args: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    request_search_args: type[CommunitiesSearchRequestArgsSchema]
    response_handlers: dict[str, ResponseHandler]
    default_accept_mimetype: str
    error_handlers: dict[type[Exception], Callable[..., Any]]
