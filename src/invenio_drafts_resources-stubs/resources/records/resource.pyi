# Written by rpte-stubs. Put changes into stubs.toml, not here. 54e2a3099d10341c
from typing import Any, NoReturn

from flask.blueprints import Blueprint
from flask_resources import (
    JSONSerializer as JSONSerializer,
    ResponseHandler as ResponseHandler,
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
    with_content_negotiation as with_content_negotiation,
)
from invenio_drafts_resources.resources.records.config import RecordResourceConfig
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.resources import (
    RecordResource as RecordResourceBase,
    RecordResourceConfig as RecordResourceConfigBase,
)
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_extra_args as request_extra_args,
    request_headers as request_headers,
    request_read_args as request_read_args,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference

from .errors import RedirectException as RedirectException

type _JSON = dict[str, Any]

class RecordResource(RecordResourceBase):
    config: RecordResourceConfig | type[RecordResourceConfig]  # type: ignore
    service: RecordService  # type: ignore

    def create_blueprint(self, **options: str) -> Blueprint: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search_user_records(self) -> tuple[dict[str, Any], int]: ...
    def search_versions(self) -> tuple[dict[str, Any], int]: ...
    def new_version(self) -> tuple[dict[str, Any], int]: ...
    def edit(self) -> tuple[dict[str, Any], int]: ...
    def publish(self) -> tuple[dict[str, Any], int]: ...
    def import_files(self) -> tuple[dict[str, Any], int]: ...
    def read_latest(self) -> NoReturn: ...
    def read_draft(self) -> tuple[dict[str, Any], int]: ...
    def update_draft(self) -> tuple[dict[str, Any], int]: ...
    def delete_draft(self) -> tuple[str, int]: ...
