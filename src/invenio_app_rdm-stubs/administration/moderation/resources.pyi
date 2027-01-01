# Written by rpte-stubs. Put changes into stubs.toml, not here. f062335ac2f37bac
from collections.abc import Mapping
from typing import Any

from flask_resources import (
    Resource as Resource,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_rdm_records.requests import RecordDeletion as RecordDeletion
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.records.resource import (
    request_extra_args as request_extra_args,
    request_search_args as request_search_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference
from invenio_records_resources.services import (
    LinksTemplate as LinksTemplate,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_requests import current_requests_service as current_requests_service
from invenio_requests.resources.requests.config import RequestsResourceConfig as RequestsResourceConfig
from invenio_search.engine import dsl as dsl
from marshmallow.fields import Field

type _JSON = dict[str, Any]

class AdministrationModerationRequestsResourceConfig(RequestsResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]

class AdministrationModerationRequestsResource(ErrorHandlersMixin, Resource):
    config: AdministrationModerationRequestsResourceConfig  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
