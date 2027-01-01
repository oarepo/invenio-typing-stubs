# Written by rpte-stubs. Put changes into stubs.toml, not here. e242d00dea1fa6da
from collections.abc import Callable, Generator, Iterable, Iterator
from contextlib import contextmanager
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from invenio_records.api import Record as Record
from invenio_records.dumpers.base import Dumper
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl, search as search
from invenio_search.utils import build_alias_name as build_alias_name
from kombu import Producer as KombuProducer
from kombu.entity import Exchange, Queue
from kombu.message import Message
from opensearch_dsl.index import Index
from opensearchpy.client import OpenSearch
from vine.promises import promise
from werkzeug.local import LocalProxy

from .proxies import current_record_to_index as current_record_to_index
from .signals import before_record_index as before_record_index

type _JSON = dict[str, Any]

bulk: Callable[..., tuple[int, int] | tuple[int, list[dict[str, Any]]]]

class Producer(KombuProducer):
    def publish(self, data: dict[str, str | None], **kwargs: Any) -> promise: ...

class RecordIndexer(object):
    record_cls: type[Record]
    record_dumper: Dumper | None
    client: Incomplete
    _exchange: Exchange | None
    _queue: Queue | LocalProxy | None
    _record_to_index: Callable[[Record], str | tuple[str, str] | None] | LocalProxy
    _routing_key: str | None
    _version_type: str
    _publish_kwargs: dict[str, Any] | None
    _bulk_index_max_items: int

    def __init__(
        self,
        search_client: OpenSearch | None = None,
        exchange: Exchange | None = None,
        queue: Queue | LocalProxy | None = None,
        routing_key: str | None = None,
        version_type: str | None = None,
        record_to_index: Callable[[Record], str | tuple[str, str] | None] | None = None,
        record_cls: type[Record] | None = None,
        record_dumper: Dumper | None = None,
        publish_kwargs: dict[str, Any] | None = None,
        bulk_index_max_items: int = 10000,
    ) -> None: ...
    def record_to_index(self, record: Record) -> str: ...
    @property
    def mq_queue(self) -> Queue | LocalProxy: ...
    @property
    def mq_exchange(self) -> Exchange: ...
    @property
    def mq_routing_key(self) -> str: ...
    @property
    def mq_publish_kwargs(self) -> dict[str, Any]: ...
    def index(self, record: Record, arguments: dict[str, bool] | None = None, **kwargs: Any) -> dict[str, Any]: ...
    def create(self, record: Record, arguments: dict[str, Any] | None = None, **kwargs: Any) -> dict[str, Any]: ...
    def index_by_id(self, record_uuid: UUID, **kwargs: Any) -> dict[str, Any]: ...
    def refresh(self, index: Index | None = None, **kwargs: Any) -> dict[str, dict[str, int]]: ...
    def exists(self, index: Index | None = None, **kwargs: Any) -> bool: ...
    def delete(self, record: Record, **kwargs: Any) -> dict[str, Any]: ...
    def delete_by_id(self, record_uuid: UUID, **kwargs: Any) -> None: ...
    def bulk_index(self, record_id_iterator: Iterable[str | int | UUID]) -> None: ...
    def bulk_delete(self, record_id_iterator: Iterable[str | int | UUID]) -> None: ...
    def process_bulk_queue(
        self, search_bulk_kwargs: _JSON | None = None, bulk_index_max_items: int | None = None
    ) -> tuple[int, int]: ...
    @contextmanager
    def create_producer(self) -> Generator[Producer, None, None]: ...
    def _bulk_op(
        self, record_id_iterator: Iterable[str | int | UUID], op_type: str, index: str | None = None
    ) -> None: ...
    def _actionsiter(self, message_iterator: Iterator[Message]) -> Iterator[dict[str, Any]]: ...
    def _delete_action(self, payload: dict[str, str | None]) -> dict[str, int | str]: ...
    def _index_action(self, payload: dict[str, str | None]) -> dict[str, Any]: ...
    def _prepare_index(self, index: str) -> str: ...
    def _prepare_record(
        self, record: Record, index: str, arguments: dict[str, bool] | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

class BulkRecordIndexer(RecordIndexer):
    def index(self, record: Record) -> None: ...
    def index_by_id(self, record_uuid: UUID) -> None: ...
    def delete(self, record: Record) -> None: ...
    def delete_by_id(self, record_uuid: UUID) -> None: ...
