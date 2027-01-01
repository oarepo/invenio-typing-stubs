# Written by rpte-stubs. Put changes into stubs.toml, not here. 0cfb3199a9cd605b
from abc import ABC, abstractmethod
from io import IOBase
from typing import Any

from invenio_records_resources.records.api import FileRecord

class FileExtractor(ABC):
    @abstractmethod
    def can_process(self, file_record: FileRecord) -> bool: ...
    @abstractmethod
    def list(self, file_record: FileRecord) -> dict[str, Any]: ...
    @abstractmethod
    def open(self, file_record: FileRecord, path: str) -> IOBase: ...
