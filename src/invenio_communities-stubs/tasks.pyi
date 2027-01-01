# Written by rpte-stubs. Put changes into stubs.toml, not here. 68ae5d74466b2b50
from celery import shared_task

@shared_task
def clear_cache() -> None: ...
