# Written by rpte-stubs. Put changes into stubs.toml, not here. ac58b9d6229363a5
from typing import Any

from flask_principal import Identity
from invenio_files_rest.errors import FileSizeError as FileSizeError
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.files.service import FileService

from ....proxies import current_transfer_registry as current_transfer_registry
from ...errors import FilesCountExceededException as FilesCountExceededException
from ...uow import RecordCommitOp as RecordCommitOp
from .base import FileServiceComponent as FileServiceComponent

type _JSON = dict[str, Any]

class FileMetadataComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def init_files(self, identity: Identity, id_: str, record: Record, data: list[_JSON]) -> None: ...
    def update_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, data: _JSON
    ) -> None: ...
    def update_transfer_metadata(
        self, identity: Identity, id: str, file_key: str, record: Record, transfer_metadata: dict[str, str]
    ) -> None: ...
    def commit_file(self, identity: Identity, id_: str, file_key: str, record: Record) -> None: ...
