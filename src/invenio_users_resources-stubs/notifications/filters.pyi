# Written by rpte-stubs. Put changes into stubs.toml, not here. 42e5257dc9d8131b
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.filters import RecipientFilter as RecipientFilter

class UserPreferencesRecipientFilter(RecipientFilter):
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...
