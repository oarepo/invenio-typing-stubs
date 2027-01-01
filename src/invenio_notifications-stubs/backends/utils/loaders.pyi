# Written by rpte-stubs. Put changes into stubs.toml, not here. 8004dcdad67a0b89
from invenio_i18n import force_locale as force_locale, get_locale as get_locale
from invenio_i18n.proxies import current_i18n as current_i18n
from invenio_notifications.models import Notification, Recipient

class JinjaTemplateLoaderMixin:
    template_folder: str

    def render_template(self, notification: Notification, recipient: Recipient) -> dict[str, str]: ...
