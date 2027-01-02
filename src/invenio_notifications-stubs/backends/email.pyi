# Written by rpte-stubs. Put changes into stubs.toml, not here. ad038f0b2c25946d
from invenio_mail.tasks import send_email as send_email
from invenio_notifications.models import Notification, Recipient
from marshmallow_utils.html import strip_html as strip_html

from .base import NotificationBackend as NotificationBackend
from .utils.loaders import JinjaTemplateLoaderMixin as JinjaTemplateLoaderMixin

class EmailNotificationBackend(NotificationBackend, JinjaTemplateLoaderMixin):
    id: str

    def _resolve_email(self, recipient: Recipient) -> str: ...
    def send(self, notification: Notification, recipient: Recipient) -> None: ...
