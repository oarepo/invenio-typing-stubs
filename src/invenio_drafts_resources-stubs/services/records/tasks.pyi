# Written by rpte-stubs. Put changes into stubs.toml, not here. 8e9ce8e63c7800e7
from celery import shared_task

@shared_task(ignore_result=True)
def cleanup_drafts(seconds: int = 3600, search_gc_deletes: int = 60, batch_size: int = 1000) -> None: ...
