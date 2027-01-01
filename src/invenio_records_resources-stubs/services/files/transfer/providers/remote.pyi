# Written by rpte-stubs. Put changes into stubs.toml, not here. a59e7a52d63bf99e
from typing import Any

from flask.wrappers import Response
from invenio_files_rest.models import FileInstance as FileInstance, ObjectVersion as ObjectVersion
from invenio_records_resources.records.api import FileRecord, Record
from marshmallow import validates
from marshmallow.fields import String

from ...schema import BaseTransferSchema as BaseTransferSchema
from ..base import Transfer as Transfer, TransferStatus as TransferStatus
from ..constants import REMOTE_TRANSFER_TYPE as REMOTE_TRANSFER_TYPE

class RemoteTransferBase(Transfer):
    class Schema(BaseTransferSchema):
        url: String

        @validates("url")
        def validate_names(self, value: str) -> None: ...

class RemoteTransfer(RemoteTransferBase):
    transfer_type: str

    @property
    def status(self) -> str: ...
    def send_file(self, *, as_attachment: bool, **kwargs: Any) -> Response: ...
    def init_file(self, record: Record, file_metadata: dict[str, Any], **kwargs: Any) -> FileRecord: ...
