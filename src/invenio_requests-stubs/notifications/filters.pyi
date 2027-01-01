# Written by rpte-stubs. Put changes into stubs.toml, not here. 3f13b3dc939d37b9
from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.filters import RecipientFilter

class UserRecipientFilter(RecipientFilter):
    _key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> dict[str, Recipient]: ...
