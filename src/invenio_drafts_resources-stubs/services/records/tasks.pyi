# Written by rpte-stubs. Put changes into stubs.toml, not here. f6c930b02d39f7cf
from celery import shared_task
from invenio_records_resources.proxies import current_service_registry as current_service_registry

@shared_task(ignore_result=True)
def cleanup_drafts(seconds: int = 3600, search_gc_deletes: int = 60, batch_size: int = 1000) -> None: ...
