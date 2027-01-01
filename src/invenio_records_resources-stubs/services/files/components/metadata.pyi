# Written by rpte-stubs. Put changes into stubs.toml, not here. a98817f8c2a6584f
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.files.service import FileService

from .base import FileServiceComponent

type _JSON = dict[str, Any]

class FileMetadataComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def init_files(self, identity: Identity, id_: str, record: Record, data: _JSON) -> None: ...
    def update_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, data: _JSON
    ) -> None: ...
    def update_transfer_metadata(
        self, identity: Identity, id: str, file_key: str, record: Record, transfer_metadata: dict[str, str]
    ) -> None: ...
    def commit_file(self, identity: Identity, id_: str, file_key: str, record: Record) -> None: ...
