# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c5ea93915714de8
from celery import shared_task

@shared_task(ignore_result=True)
def update_collections_size() -> None: ...
