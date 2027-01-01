# Written by rpte-stubs. Put changes into stubs.toml, not here. 81043afc6ad35e65
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_pidstore.errors import PIDAlreadyExists as PIDAlreadyExists, PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records.systemfields.relations.errors import InvalidRelationValue as InvalidRelationValue
from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_records_resources.services.records.results import RecordItem
from invenio_records_resources.services.records.service import RecordService
from invenio_vocabularies.contrib.names.services import NamesService
from invenio_vocabularies.contrib.subjects.services import SubjectsService

from .datastreams import StreamEntry as StreamEntry
from .errors import WriterError as WriterError
from .tasks import write_entry as write_entry, write_many_entry as write_many_entry

class BaseWriter(ABC):
    is_async: bool

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @abstractmethod
    def write(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    @abstractmethod
    def write_many(self, stream_entries: list[StreamEntry], *args: Any, **kwargs: Any) -> list[StreamEntry] | None: ...

class ServiceWriter(BaseWriter):
    _service: RecordService | NamesService | SubjectsService
    _identity: Identity
    _insert: bool
    _update: bool

    def __init__(
        self,
        service_or_name: str,
        *args: Any,
        identity: Identity | None = None,
        insert: bool = True,
        update: bool = False,
        **kwargs: Any,
    ) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> tuple[str, str]: ...
    def _resolve(self, id_: str) -> RecordItem: ...
    def _do_update(self, entry: dict[str, Any]) -> StreamEntry: ...
    def write(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def write_many(self, stream_entries: list[StreamEntry], *args: Any, **kwargs: Any) -> list[StreamEntry]: ...

class YamlWriter(BaseWriter):
    _filepath: Path

    def __init__(self, filepath: str, *args: Any, **kwargs: Any) -> None: ...
    def write(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def write_many(self, stream_entries: list[StreamEntry], *args: Any, **kwargs: Any) -> None: ...

class AsyncWriter(BaseWriter):
    is_async: bool
    _writer: dict[str, Any]

    def __init__(self, writer: dict[str, Any], *args: Any, **kwargs: Any) -> None: ...
    def write(
        self, stream_entry: StreamEntry, subtask_run_id: str | None = None, *args: Any, **kwargs: Any
    ) -> StreamEntry: ...
    def write_many(
        self, stream_entries: list[StreamEntry], subtask_run_id: str | None = None, *args: Any, **kwargs: Any
    ) -> list[StreamEntry]: ...
