# Written by rpte-stubs. Put changes into stubs.toml, not here. ca20cfef8242be33
from typing import Any

from flask_resources import resource_requestctx as resource_requestctx, response_handler as response_handler
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_records_resources.resources.records.resource import (
    request_data as request_data,
    request_headers as request_headers,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
    route as route,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference
from invenio_vocabularies.resources.config import VocabulariesResourceConfig, VocabularyTypeResourceConfig
from invenio_vocabularies.services.service import VocabulariesService, VocabularyTypeService

type _JSON = dict[str, Any]

class VocabulariesResource(RecordResource):
    config: VocabulariesResourceConfig | type[VocabulariesResourceConfig]  # type: ignore
    service: VocabulariesService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def create(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
    def update(self) -> tuple[_JSON, int]: ...
    def delete(self) -> tuple[str, int]: ...
    def launch(self) -> tuple[str, int]: ...

class VocabulariesAdminResource(RecordResource):
    config: VocabularyTypeResourceConfig | type[VocabularyTypeResourceConfig]  # type: ignore
    service: VocabularyTypeService  # type: ignore

    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
