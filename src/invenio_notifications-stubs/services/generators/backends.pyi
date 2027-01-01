# Written by rpte-stubs. Put changes into stubs.toml, not here. 8bdadac0eaad2528
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification, Recipient

class RecipientBackendGenerator(ABC):
    @abstractmethod
    def __call__(self, notification: Notification, recipient: Recipient, backends: list[str]) -> str: ...

class EmailBackendGenerator(RecipientBackendGenerator):
    def __call__(self, notification: Notification, recipient: Recipient, backends: list[str]) -> str: ...

UserEmailBackend = EmailBackendGenerator
