# Written by rpte-stubs. Put changes into stubs.toml, not here. 8aae01ac3eb551fb
from flask_principal import Identity
from invenio_records_resources.proxies import current_transfer_registry as current_transfer_registry
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.files.transfer.providers.multipart import MultipartTransfer as MultipartTransfer
from werkzeug.wsgi import LimitedStream

from ...errors import FailedFileUploadException as FailedFileUploadException, TransferException as TransferException
from .base import FileServiceComponent as FileServiceComponent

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
