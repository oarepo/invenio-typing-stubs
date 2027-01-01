# Written by rpte-stubs. Put changes into stubs.toml, not here. b8c4d5870e881ec3
from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.files.service import FileService
from werkzeug.wsgi import LimitedStream

from .base import FileServiceComponent

class FileMultipartContentComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def set_multipart_file_content(
        self,
        identity: Identity,
        id: str,
        file_key: str,
        part: int,
        stream: LimitedStream,
        content_length: int,
        record: Record,
    ) -> None: ...
