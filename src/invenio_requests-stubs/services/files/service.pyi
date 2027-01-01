# Written by rpte-stubs. Put changes into stubs.toml, not here. d3f749dadbf7f0df
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import FileService, ServiceSchemaWrapper
from invenio_records_resources.services.base.links import EndpointLink, LinksTemplate
from invenio_records_resources.services.files.results import FileItem
from invenio_requests.records.api import Request
from invenio_requests.services.files.config import RequestFileItem, RequestFilesServiceConfig
from invenio_requests.services.schemas import RequestFileSchema
from werkzeug.wsgi import LimitedStream

class RequestFilesService(FileService):
    config: RequestFilesServiceConfig  # type: ignore

    def _wrap_schema(self, schema: type[RequestFileSchema]) -> ServiceSchemaWrapper: ...
    @property
    def request_cls(self) -> type[Request]: ...
    def links_tpl_factory(self, links: dict[str, EndpointLink], **context: Any) -> LinksTemplate: ...
    def create_file(
        self,
        identity: Identity,
        id_: UUID,
        key: str,
        stream: LimitedStream,
        content_length: int,
        uow: UnitOfWork | None = None,
    ) -> RequestFileItem: ...
    def delete_file(
        self,
        identity: Identity,
        id_: UUID,
        file_key: str | None = None,
        file_id: str | None = None,
        uow: UnitOfWork | None = None,
    ) -> RequestFileItem: ...
    def read_file(self, identity: Identity, id_: UUID, file_key: str) -> FileItem: ...
