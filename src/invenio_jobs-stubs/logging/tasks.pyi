# Written by rpte-stubs. Put changes into stubs.toml, not here. 9f5e6a24ddb01963
from celery import shared_task

@shared_task
def delete_logs() -> None: ...
