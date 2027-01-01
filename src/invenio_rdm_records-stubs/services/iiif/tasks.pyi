# Written by rpte-stubs. Put changes into stubs.toml, not here. 6e6baca8ec0750eb
from celery import shared_task
from invenio_db import db as db
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service

from .storage import tiles_storage as tiles_storage

@shared_task(ignore_result=True)
def generate_tiles(record_id: str, file_key: str, file_type: str) -> None: ...
@shared_task(ignore_result=True, max_retries=4, retry_backoff=10 * 60)
def cleanup_tiles_file(record_id: str, tile_file_key: str, retry: bool = True) -> None: ...
