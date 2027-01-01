# Written by rpte-stubs. Put changes into stubs.toml, not here. 2db80c257f9e6ab4
from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_indexer.proxies import current_indexer_registry as current_indexer_registry
from invenio_indexer.tasks import process_bulk_queue as process_bulk_queue
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError

from .proxies import (
    current_notifications_registry as current_notifications_registry,
    current_service_registry as current_service_registry,
)

def _published_fallback_service_id(service_id: str) -> str: ...
@shared_task(ignore_result=True)
def extract_file_metadata(service_id: str, record_id: str, file_key: str) -> None: ...
@shared_task(ignore_result=True)
def send_change_notifications(record_type: str, records_info: list[tuple[int, str, int]]) -> None: ...
@shared_task(ignore_result=True)
def manage_indexer_queues() -> None: ...
