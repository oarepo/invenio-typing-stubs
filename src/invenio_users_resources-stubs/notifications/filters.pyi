# Written by rpte-stubs. Put changes into stubs.toml, not here. d5522f355b6595fe
from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.filters import RecipientFilter

class UserPreferencesRecipientFilter(RecipientFilter):
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> dict[str, Recipient]: ...
