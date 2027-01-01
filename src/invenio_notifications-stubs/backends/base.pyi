# Written by rpte-stubs. Put changes into stubs.toml, not here. 29605e5e17fac3ba
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification, Recipient

class NotificationBackend(ABC):
    id: str | None

    @abstractmethod
    def send(self, notification: Notification, recipient: Recipient) -> None: ...
