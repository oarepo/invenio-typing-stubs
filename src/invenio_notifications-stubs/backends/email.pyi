# Written by rpte-stubs. Put changes into stubs.toml, not here. e1f8511737a3b487
from invenio_mail.tasks import send_email as send_email
from invenio_notifications.models import Notification, Recipient

from .base import NotificationBackend as NotificationBackend
from .utils.loaders import JinjaTemplateLoaderMixin as JinjaTemplateLoaderMixin

class EmailNotificationBackend(NotificationBackend, JinjaTemplateLoaderMixin):
    id: str

    def _resolve_email(self, recipient: Recipient) -> str: ...
    def send(self, notification: Notification, recipient: Recipient) -> None: ...
