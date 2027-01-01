# Written by rpte-stubs. Put changes into stubs.toml, not here. 6b6a6ed058b3c079
from collections.abc import Callable, Generator
from logging import Logger
from typing import Any, NoReturn

from invenio_records_resources.services.records.results import RecordItem
from invenio_vocabularies.datastreams.readers import BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

class StreamEntry:
    entry: dict[str, Any] | RecordItem
    record: RecordItem | None
    filtered: bool
    errors: list[str]
    op_type: str | None
    exc: Exception | None

    def __init__(
        self,
        entry: dict[str, Any] | RecordItem,
        record: RecordItem | None = None,
        errors: list[str] | None = None,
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
    def process_batch(self, batch: list[StreamEntry]) -> Generator[StreamEntry, None, None]: ...
    def process(self, *args: Any, **kwargs: Any) -> Generator[StreamEntry, None, None]: ...
    def read(self) -> Generator[StreamEntry, None, None]: ...
    def transform(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def _prepare_async_context(self) -> str: ...
    def write(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...
    def batch_write(
        self, stream_entries: list[StreamEntry], *args: Any, **kwargs: Any
    ) -> Generator[StreamEntry, None, None]: ...
    def total(self, *args: Any, **kwargs: Any) -> NoReturn: ...
