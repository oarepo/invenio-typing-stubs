# Written by rpte-stubs. Put changes into stubs.toml, not here. 553968af6e9ebe4e
from collections.abc import Mapping
from typing import Any

from flask_resources import Resource
from invenio_records_resources.resources.errors import ErrorHandlersMixin
from invenio_requests.resources.requests.config import RequestsResourceConfig
from marshmallow.fields import Field

type _JSON = dict[str, Any]

class AdministrationModerationRequestsResourceConfig(RequestsResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]

class AdministrationModerationRequestsResource(ErrorHandlersMixin, Resource):
    config: AdministrationModerationRequestsResourceConfig  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
