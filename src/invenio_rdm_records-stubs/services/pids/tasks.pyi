# Written by rpte-stubs. Put changes into stubs.toml, not here. 5d923548a1f5b7c5
from celery import shared_task
from invenio_access.permissions import system_identity as system_identity

from ...proxies import current_rdm_records as current_rdm_records

@shared_task(ignore_result=True)
def register_or_update_pid(recid: str, scheme: str, parent: bool = False) -> None: ...
