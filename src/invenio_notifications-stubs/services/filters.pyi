# Written by rpte-stubs. Put changes into stubs.toml, not here. c96c9b37e4eb79ce
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification, Recipient

class RecipientFilter(ABC):
    @abstractmethod
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> dict[str, Recipient]: ...

class KeyRecipientFilter(RecipientFilter):
    _key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> dict[str, Recipient]: ...
