# Written by rpte-stubs. Put changes into stubs.toml, not here. 044cf844b797fab9
from invenio_notifications.models import Notification, Recipient

class JinjaTemplateLoaderMixin:
    template_folder: str

    def render_template(self, notification: Notification, recipient: Recipient) -> dict[str, str]: ...
