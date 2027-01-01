# Written by rpte-stubs. Put changes into stubs.toml, not here. d68dbf9ccc95107c
from typing import Any

from celery import shared_task

StatsRDMReindexTask: dict[str, Any]

@shared_task(ignore_result=True)
def update_expired_embargos() -> None: ...
@shared_task(ignore_result=True)
def reindex_stats(stats_indices: list[str]) -> str: ...
@shared_task(ignore_result=True)
def send_post_published_signal(pid: str) -> None: ...
