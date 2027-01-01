# Written by rpte-stubs. Put changes into stubs.toml, not here. 63401fc87674b064
from typing import Any

from flask.wrappers import Response
from invenio_records_resources.records.api import FileRecord, Record
from marshmallow import validates
from marshmallow.fields import String

from ...schema import BaseTransferSchema
from ..base import Transfer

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
