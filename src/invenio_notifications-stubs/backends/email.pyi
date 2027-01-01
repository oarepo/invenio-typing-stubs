# Written by rpte-stubs. Put changes into stubs.toml, not here. 9077403173d93dbf
from invenio_notifications.models import Notification, Recipient

from .base import NotificationBackend
from .utils.loaders import JinjaTemplateLoaderMixin

class EmailNotificationBackend(NotificationBackend, JinjaTemplateLoaderMixin):
    id: str

    def _resolve_email(self, recipient: Recipient) -> str: ...
    def send(self, notification: Notification, recipient: Recipient) -> None: ...
