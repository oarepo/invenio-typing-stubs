# Written by rpte-stubs. Put changes into stubs.toml, not here. 285fe41733fd7a4d
from collections.abc import Mapping
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import FileService as FileService, ServiceSchemaWrapper as ServiceSchemaWrapper
from invenio_records_resources.services.base.links import (
    ConditionalLink,
    EndpointLink,
    ExternalLink,
    LinksTemplate as LinksTemplate,
)
from invenio_records_resources.services.files.results import FileItem
from invenio_records_resources.services.uow import RecordCommitOp as RecordCommitOp, unit_of_work as unit_of_work
from invenio_requests.records.api import Request
from invenio_requests.services.files.config import RequestFileItem, RequestFilesServiceConfig
from invenio_requests.services.files.errors import (
    RequestFileArgumentMissingError as RequestFileArgumentMissingError,
    RequestFileNotFoundError as RequestFileNotFoundError,
    RequestFileSizeLimitError as RequestFileSizeLimitError,
)
from invenio_requests.services.schemas import RequestFileSchema
from werkzeug.wsgi import LimitedStream

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class RequestFilesService(FileService):
    config: RequestFilesServiceConfig  # type: ignore

    def _wrap_schema(self, schema: type[RequestFileSchema]) -> ServiceSchemaWrapper: ...
    @property
    def request_cls(self) -> type[Request]: ...
    def links_tpl_factory(self, links: _Links, **context: Any) -> LinksTemplate: ...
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
