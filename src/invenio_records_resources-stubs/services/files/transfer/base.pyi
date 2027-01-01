# Written by rpte-stubs. Put changes into stubs.toml, not here. e803c0b2b202adf3
from abc import ABC
from typing import Any

from flask.wrappers import Response
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService
from urllib3.response import HTTPResponse
from werkzeug.wsgi import LimitedStream

from ..schema import BaseTransferSchema

class TransferStatus:
    PENDING: str
    COMPLETED: str
    FAILED: str

class Transfer(ABC):
    transfer_type: str
    Schema: type[BaseTransferSchema]
    record: Record
    key: str
    file_service: FileService | None
    uow: UnitOfWork | None

    def __init__(
        self,
        record: Record,
        key: str,
        file_service: FileService | None,
        file_record: FileRecord | None = None,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def init_file(self, record: Record, file_metadata: dict[str, Any], **kwargs: Any) -> FileRecord: ...
    @property
    def file_record(self) -> FileRecord: ...
    def set_file_content(self, stream: HTTPResponse | LimitedStream, content_length: int | None) -> None: ...
    def commit_file(self) -> None: ...
    def delete_file(self) -> None: ...
    @property
    def status(self) -> str: ...
    def expand_links(self, identity: Identity, self_url: str) -> dict[str, list[dict[str, int | str]] | None]: ...
    def send_file(self, *, restricted: bool, as_attachment: bool) -> Response: ...
