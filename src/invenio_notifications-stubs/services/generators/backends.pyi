# Written by rpte-stubs. Put changes into stubs.toml, not here. 6842f181aaa86bc6
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification, Recipient

from ...backends.email import EmailNotificationBackend as EmailNotificationBackend

class RecipientBackendGenerator(ABC):
    @abstractmethod
    def __call__(self, notification: Notification, recipient: Recipient, backends: list[str]) -> str: ...

class EmailBackendGenerator(RecipientBackendGenerator):
    def __call__(self, notification: Notification, recipient: Recipient, backends: list[str]) -> str: ...

UserEmailBackend = EmailBackendGenerator
