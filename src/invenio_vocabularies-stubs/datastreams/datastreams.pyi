# Written by rpte-stubs. Put changes into stubs.toml, not here. 7033511e26cd4431
from collections.abc import Callable, Iterator
from logging import Logger
from typing import Any

from invenio_access.permissions import system_identity as system_identity, system_user_id as system_user_id
from invenio_access.utils import get_identity as get_identity
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_base.utils import obj_or_import_string as obj_or_import_string
from invenio_jobs.logging.jobs import EMPTY_JOB_CTX as EMPTY_JOB_CTX, job_context as job_context
from invenio_jobs.proxies import current_runs_service as current_runs_service
from invenio_records_resources.services.records.results import RecordItem
from invenio_vocabularies.datastreams.readers import BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

from .errors import (
    IncompleteReadError as IncompleteReadError,
    ReaderError as ReaderError,
    TransformerError as TransformerError,
    WriterError as WriterError,
)

type _JSON = dict[str, Any]

class StreamEntry:
    entry: _JSON | Any
    record: RecordItem | None
    filtered: bool
    errors: list[str]
    op_type: str | None
    exc: Exception | None

    def __init__(
        self,
        entry: dict[str, Any] | RecordItem,
        record: Any = None,
        errors: list[Any] | None = None,
        op_type: str | None = None,
        exc: Exception | None = None,
    ) -> None: ...
    def log_errors(self, logger: Logger | None = None) -> None: ...

class DataStream:
    _readers: list[BaseReader]
    _transformers: list[BaseTransformer]
    _writers: list[BaseWriter]
    batch_size: int
    write_many: bool
    run_subtasks: bool
    _filters: list[Callable[[StreamEntry], bool]]

    def __init__(
        self,
        readers: list[BaseReader],
        writers: list[BaseWriter],
        transformers: list[BaseTransformer] | None = None,
        batch_size: int = 100,
        write_many: bool = False,
        run_subtasks: bool = True,
        filters: list[str | Callable[[StreamEntry], bool]] | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def filter(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> bool: ...
    def process_batch(self, batch: list[StreamEntry]) -> Iterator[StreamEntry]: ...
    def process(self, *args: Any, **kwargs: Any) -> Iterator[StreamEntry]: ...
    def read(self) -> Iterator[StreamEntry]: ...
    def transform(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def _prepare_async_context(self) -> str: ...
    def write(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def batch_write(self, stream_entries: list[StreamEntry], *args: Any, **kwargs: Any) -> Iterator[StreamEntry]: ...
    def total(self, *args: Any, **kwargs: Any) -> Any: ...
