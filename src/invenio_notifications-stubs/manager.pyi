# Written by rpte-stubs. Put changes into stubs.toml, not here. b5acfa318d8bd564
from celery.result import AsyncResult
from invenio_notifications.backends.email import EmailNotificationBackend
from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.builders import NotificationBuilder

from .tasks import broadcast_notification as broadcast_notification, dispatch_notification as dispatch_notification

class NotificationManager:
    backends: dict[str, EmailNotificationBackend]
    builders: dict[str, type[NotificationBuilder]]

    def __init__(
        self, backends: dict[str, EmailNotificationBackend], builders: dict[str, type[NotificationBuilder]]
    ) -> None: ...
    def broadcast(self, notification: Notification, eager: bool = False) -> AsyncResult: ...
    def handle_broadcast(self, notification: Notification) -> None: ...
    def handle_dispatch(self, backend_id: str, recipient: Recipient, notification: Notification) -> None: ...
