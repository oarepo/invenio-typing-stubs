# Written by rpte-stubs. Put changes into stubs.toml, not here. 710eee2a67279d4f
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    JSONSerializer as JSONSerializer,
    ResponseHandler as ResponseHandler,
    create_error_handler as create_error_handler,
)
from invenio_communities.communities.resources.args import (
    CommunitiesSearchRequestArgsSchema as CommunitiesSearchRequestArgsSchema,
)
from invenio_communities.communities.resources.serializer import UICommunityJSONSerializer as UICommunityJSONSerializer
from invenio_communities.errors import (
    CommunityDeletedError as CommunityDeletedError,
    CommunityError,
    CommunityFeaturedEntryDoesNotExistError as CommunityFeaturedEntryDoesNotExistError,
    LogoFileNotFoundError as LogoFileNotFoundError,
    LogoNotFoundError as LogoNotFoundError,
    LogoSizeLimitError as LogoSizeLimitError,
    OpenRequestsForCommunityDeletionError as OpenRequestsForCommunityDeletionError,
    SetDefaultCommunityError as SetDefaultCommunityError,
)
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfig
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_requests.resources.requests.config import RequestSearchRequestArgsSchema as RequestSearchRequestArgsSchema
from marshmallow.fields import Field
from werkzeug.wrappers.response import Response

community_error_handlers: dict[type[CommunityError], Callable[[CommunityError], Response | HTTPJSONException]]

class CommunityResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_search_args: type[CommunitiesSearchRequestArgsSchema]
    request_view_args: Mapping[str, Field]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    request_community_requests_search_args: type[RequestSearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]
