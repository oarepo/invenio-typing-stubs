# Written by rpte-stubs. Put changes into stubs.toml, not here. 6d1dce909c73e46f
from typing import Any

from invenio_records_resources.records.api import FileRecord, Record
from marshmallow import validates
from marshmallow.fields import String, Url
from urllib3.response import HTTPResponse

from ...schema import BaseTransferSchema
from .remote import RemoteTransferBase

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
