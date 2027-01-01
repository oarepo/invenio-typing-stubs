# Written by rpte-stubs. Put changes into stubs.toml, not here. a3ab79f8ad952237
from abc import ABC, abstractmethod
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_records.dictutils import dict_lookup as dict_lookup

class RecipientFilter(ABC):
    @abstractmethod
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...

class KeyRecipientFilter(RecipientFilter):
    _key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...
