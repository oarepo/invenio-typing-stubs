# Written by rpte-stubs. Put changes into stubs.toml, not here. 93f0c5ebe98c3b66
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.filters import RecipientFilter as RecipientFilter
from invenio_records.dictutils import dict_lookup as dict_lookup

class UserRecipientFilter(RecipientFilter):
    _key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...
