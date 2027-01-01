# Written by rpte-stubs. Put changes into stubs.toml, not here. 7ffb72411fc6648e
from celery import shared_task

@shared_task(ignore_result=True)
def register_or_update_pid(recid: str, scheme: str, parent: bool = False) -> None: ...
