# Written by rpte-stubs. Put changes into stubs.toml, not here. 97a35f868b557397
from io import IOBase

from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService

from ....proxies import current_transfer_registry as current_transfer_registry
from ...errors import FailedFileUploadException as FailedFileUploadException, TransferException as TransferException
from .base import FileServiceComponent as FileServiceComponent

class FileContentComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def set_file_content(
        self, identity: Identity, id: str, file_key: str, stream: IOBase, content_length: int | None, record: Record
    ) -> None: ...
    def get_file_content(self, identity: Identity, id: str, file_key: str, record: Record) -> None: ...
    def delete_file(
        self, identity: Identity, id_: str, file_key: str, record: Record, deleted_file: FileRecord
    ) -> None: ...
