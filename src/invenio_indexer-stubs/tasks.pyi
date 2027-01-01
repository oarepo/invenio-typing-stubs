# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f9fde7a0fee2926
from celery import shared_task

@shared_task(ignore_result=True)
def process_bulk_queue(
    version_type: str | None = None, search_bulk_kwargs: dict[str, bool] | None = None, indexer_name: str | None = None
) -> None: ...
@shared_task(ignore_result=True)
def index_record(record_uuid: str, indexer_name: str | None = None) -> None: ...
@shared_task(ignore_result=True)
def delete_record(record_uuid: str, indexer_name: str | None = None) -> None: ...
