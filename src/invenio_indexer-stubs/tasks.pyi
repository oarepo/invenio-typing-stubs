# Written by rpte-stubs. Put changes into stubs.toml, not here. dd27fd1fb15c894c
from celery import shared_task

from .api import RecordIndexer as RecordIndexer
from .proxies import current_indexer_registry as current_indexer_registry

@shared_task(ignore_result=True)
def process_bulk_queue(
    version_type: str | None = None, search_bulk_kwargs: dict[str, bool] | None = None, indexer_name: str | None = None
) -> None: ...
@shared_task(ignore_result=True)
def index_record(record_uuid: str, indexer_name: str | None = None) -> None: ...
@shared_task(ignore_result=True)
def delete_record(record_uuid: str, indexer_name: str | None = None) -> None: ...
