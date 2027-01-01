# Written by rpte-stubs. Put changes into stubs.toml, not here. 79fb1798a2cd475b
from typing import Any

from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.transfer.base import TransferStatus as TransferStatus
from marshmallow import validates
from marshmallow.fields import String, Url
from urllib3.response import HTTPResponse

from ....uow import RecordCommitOp as RecordCommitOp, TaskOp as TaskOp
from ...schema import BaseTransferSchema as BaseTransferSchema
from ...tasks import fetch_file as fetch_file
from ..constants import FETCH_TRANSFER_TYPE as FETCH_TRANSFER_TYPE, LOCAL_TRANSFER_TYPE as LOCAL_TRANSFER_TYPE
from .remote import RemoteTransferBase as RemoteTransferBase

class FetchTransfer(RemoteTransferBase):
    transfer_type: str

    class Schema(BaseTransferSchema):
        url: Url
        error: String

        @validates("url")
        def validate_names(self, value: str) -> None: ...

    def init_file(self, record: Record, file_metadata: dict[str, Any], **kwargs: Any) -> FileRecord: ...
    def set_file_content(self, stream: HTTPResponse, content_length: int | None) -> None: ...
    def commit_file(self) -> None: ...
    @property
    def status(self) -> str: ...
