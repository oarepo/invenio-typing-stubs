# Written by rpte-stubs. Put changes into stubs.toml, not here. 083082c3ba4d546b
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService
from urllib3.response import HTTPResponse
from werkzeug.wsgi import LimitedStream

from .base import FileServiceComponent

class FileContentComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def set_file_content(
        self,
        identity: Identity,
        id: str,
        file_key: str,
        stream: HTTPResponse | LimitedStream,
        content_length: int | None,
        record: Record,
    ) -> None: ...
    def get_file_content(self, identity: Identity, id: str, file_key: str, record: Record) -> None: ...
    def delete_file(
        self, identity: Identity, id_: str, file_key: str, record: Record, deleted_file: FileRecord
    ) -> None: ...
