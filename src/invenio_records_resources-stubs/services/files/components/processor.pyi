# Written by rpte-stubs. Put changes into stubs.toml, not here. 85124ae4470a8808
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService

from .base import FileServiceComponent

class FileProcessorComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def commit_file(self, identity: Identity, id: str, file_key: str, record: Record) -> None: ...
    def extract_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, file_record: FileRecord
    ) -> None: ...
