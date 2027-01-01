# Written by rpte-stubs. Put changes into stubs.toml, not here. af41ee1653dc5145
from celery.result import AsyncResult
from invenio_notifications.backends.email import EmailNotificationBackend
from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.builders import NotificationBuilder

class NotificationManager:
    backends: dict[str, EmailNotificationBackend]
    builders: dict[str, type[NotificationBuilder]]

    def __init__(
        self, backends: dict[str, EmailNotificationBackend], builders: dict[str, type[NotificationBuilder]]
    ) -> None: ...
    def broadcast(self, notification: Notification, eager: bool = False) -> AsyncResult: ...
    def handle_broadcast(self, notification: Notification) -> None: ...
    def handle_dispatch(self, backend_id: str, recipient: Recipient, notification: Notification) -> None: ...
