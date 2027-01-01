# Written by rpte-stubs. Put changes into stubs.toml, not here. b6bebbbd8bc8857b
from celery import shared_task

@shared_task(ignore_result=True)
def generate_tiles(record_id: str, file_key: str, file_type: str) -> None: ...
@shared_task(ignore_result=True, max_retries=4, retry_backoff=10 * 60)
def cleanup_tiles_file(record_id: str, tile_file_key: str, retry: bool = True) -> None: ...
