# Written by rpte-stubs. Put changes into stubs.toml, not here. a684b832f561dfa6
from io import IOBase
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.service import RecordService

from ...base.components import BaseServiceComponent as BaseServiceComponent

type _JSON = dict[str, Any]

class FileServiceComponent(BaseServiceComponent):
    service: FileService | RecordService

    def list_files(self, identity: Identity, id_: Identity, record: Record) -> None: ...
    def init_files(self, identity: Identity, id_: str, record: Record, data: list[_JSON]) -> None: ...
    def update_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, data: _JSON
    ) -> None: ...
    def read_file_metadata(self, identity: Identity, id_: str, file_key: str, record: Record) -> None: ...
    def extract_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, file_record: FileRecord
    ) -> None: ...
    def commit_file(self, identity: Identity, id_: str, file_key: str, record: Record) -> None: ...
    def delete_file(
        self, identity: Identity, id_: str, file_key: str, record: Record, deleted_file: FileRecord
    ) -> None: ...
    def delete_all_files(self, identity: Identity, id_: str, record: Record, results: list[FileRecord]) -> None: ...
    def set_file_content(
        self, identity: Identity, id_: str, file_key: str, stream: IOBase, content_length: int | None, record: Record
    ) -> None: ...
    def get_file_content(self, identity: Identity, id_: str, file_key: str, record: Record) -> None: ...
    def get_file_transfer_metadata(
        self, identity: Identity, id: str, file_key: str, record: Record, transfer_metadata: dict[str, str]
    ) -> None: ...
    def update_file_transfer_metadata(
        self, identity: Identity, id: str, file_key: str, record: Record, transfer_metadata: dict[str, str]
    ) -> None: ...
