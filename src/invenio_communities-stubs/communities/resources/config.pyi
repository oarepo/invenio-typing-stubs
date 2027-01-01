# Written by rpte-stubs. Put changes into stubs.toml, not here. 79a91da255d79e7c
from collections.abc import Callable, Mapping

from flask_resources import HTTPJSONException, ResponseHandler
from invenio_communities.communities.resources.args import CommunitiesSearchRequestArgsSchema
from invenio_communities.errors import CommunityError
from invenio_records_resources.resources import RecordResourceConfig
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_requests.resources.requests.config import RequestSearchRequestArgsSchema
from marshmallow.fields import Field
from werkzeug.wrappers.response import Response

community_error_handlers: dict[type[CommunityError], Callable[[CommunityError], Response | HTTPJSONException]]

class CommunityResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_search_args: type[CommunitiesSearchRequestArgsSchema]
    request_view_args: Mapping[str, Field]
    error_handlers: FromConfig
    request_community_requests_search_args: type[RequestSearchRequestArgsSchema]
    response_handlers: dict[str, ResponseHandler]
