# Written by rpte-stubs. Put changes into stubs.toml, not here. f62873a2fd47ab22
from collections.abc import Callable

from _typeshed import Incomplete
from kombu.entity import Exchange as _Exchange, Queue as _Queue

INDEXER_DEFAULT_INDEX: str | None
INDEXER_MQ_EXCHANGE: _Exchange
INDEXER_MQ_QUEUE: _Queue
INDEXER_MQ_ROUTING_KEY: str
INDEXER_MQ_PUBLISH_KWARGS: dict[str, Incomplete]
INDEXER_REPLACE_REFS: bool
INDEXER_BULK_REQUEST_TIMEOUT: int
INDEXER_MAX_BULK_CONSUMERS: int
INDEXER_RECORD_TO_INDEX: str
INDEXER_BEFORE_INDEX_HOOKS: list[str | Callable[..., Incomplete]]
