# Written by rpte-stubs. Put changes into stubs.toml, not here. e095889c4b628c71
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService

from ....proxies import current_service_registry as current_service_registry
from ....tasks import extract_file_metadata as extract_file_metadata
from ...uow import TaskOp as TaskOp
from ..processors import ProcessorRunner as ProcessorRunner
from .base import FileServiceComponent as FileServiceComponent

class FileProcessorComponent(FileServiceComponent):
    service: FileService  # type: ignore

    def commit_file(self, identity: Identity, id: str, file_key: str, record: Record) -> None: ...
    def extract_file_metadata(
        self, identity: Identity, id_: str, file_key: str, record: Record, file_record: FileRecord
    ) -> None: ...
