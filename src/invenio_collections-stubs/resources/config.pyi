# Written by rpte-stubs. Put changes into stubs.toml, not here. 18e7abc5484a1987
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    JSONSerializer as JSONSerializer,
    ResourceConfig as ResourceConfig,
    ResponseHandler as ResponseHandler,
    create_error_handler as create_error_handler,
)
from invenio_i18n import gettext as _
from invenio_records_resources.resources.records.args import SearchRequestArgsSchema as SearchRequestArgsSchema
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.services.base.config import ConfiguratorMixin as ConfiguratorMixin
from marshmallow.fields import Field, Integer, String

from ..errors import (
    CollectionHasChildren as CollectionHasChildren,
    CollectionNotFound as CollectionNotFound,
    CollectionTreeHasCollections as CollectionTreeHasCollections,
    CollectionTreeNotFound as CollectionTreeNotFound,
    DuplicateSlugError as DuplicateSlugError,
    MaxCollectionsExceeded as MaxCollectionsExceeded,
    MaxDepthExceeded as MaxDepthExceeded,
    MaxTreesExceeded as MaxTreesExceeded,
)

type _Fields = Mapping[str, Field]

class CollectionsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    routes: Mapping[str, str]
    request_view_args: dict[str, Integer | String]
    request_extra_args: _Fields
    request_search_args: type[SearchRequestArgsSchema]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
