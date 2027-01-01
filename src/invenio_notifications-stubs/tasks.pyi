# Written by rpte-stubs. Put changes into stubs.toml, not here. 0a56d56e7a865eb5
from typing import Any

from celery import shared_task

@shared_task
def broadcast_notification(notification: dict[str, Any]) -> None: ...
@shared_task(max_retries=5, default_retry_delay=5 * 60)
def dispatch_notification(backend: str, recipient: dict[str, dict[str, Any]], notification: dict[str, Any]) -> None: ...
