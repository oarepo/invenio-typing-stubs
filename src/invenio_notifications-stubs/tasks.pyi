# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a21dc843362809c
from typing import Any

from celery import shared_task

from .models import Notification as Notification, Recipient as Recipient
from .proxies import current_notifications_manager as current_notifications_manager

@shared_task
def broadcast_notification(notification: dict[str, Any]) -> None: ...
@shared_task(max_retries=5, default_retry_delay=5 * 60)
def dispatch_notification(backend: str, recipient: dict[str, dict[str, Any]], notification: dict[str, Any]) -> None: ...
