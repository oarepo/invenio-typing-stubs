# Written by rpte-stubs. Put changes into stubs.toml, not here. 8b5f545eebc1490d
from typing import Any

from celery import shared_task

@shared_task(ignore_result=True)
def delete_community(community_id: str, tombstone_data: dict[str, Any]) -> None: ...
@shared_task(ignore_result=True)
def restore_community(community_id: str) -> None: ...
