# Written by rpte-stubs. Put changes into stubs.toml, not here. 0057a0f7b6edb4ef
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    JSONDeserializer as JSONDeserializer,
    JSONSerializer as JSONSerializer,
    RequestBodyParser as RequestBodyParser,
    ResourceConfig as ResourceConfig,
    ResponseHandler as ResponseHandler,
    create_error_handler as create_error_handler,
)
from invenio_communities.communities.resources.args import (
    CommunitiesSearchRequestArgsSchema as CommunitiesSearchRequestArgsSchema,
)
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import UUID, Field

from ..services.errors import ParentChildrenNotAllowed as ParentChildrenNotAllowed

type _Fields = Mapping[str, Field]

json_response_handler: ResponseHandler

class SubCommunityResourceConfig(ConfiguratorMixin, ResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: dict[str, UUID]
    request_read_args: _Fields
    request_extra_args: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    request_search_args: type[CommunitiesSearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]
    default_accept_mimetype: str
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
