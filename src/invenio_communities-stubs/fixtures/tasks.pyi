# Written by rpte-stubs. Put changes into stubs.toml, not here. dd8c2fa170588d0b
from typing import Any

from celery import shared_task

@shared_task
def create_demo_community(data: dict[str, Any], logo_path: str | None = None, feature: bool = False) -> None: ...
@shared_task
def reindex_featured_entries() -> None: ...
