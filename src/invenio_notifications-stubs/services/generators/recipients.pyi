# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ceed26a0cfe42da
from abc import ABC, abstractmethod
from collections.abc import Sequence
from re import Match

from invenio_notifications.models import Notification, Recipient

class RecipientGenerator(ABC):
    @abstractmethod
    def __call__(
        self, notification: Notification, recipients: dict[int | str, Recipient]
    ) -> Notification | dict[int | str, Recipient]: ...

class ConditionalRecipientGenerator(RecipientGenerator):
    then_: Sequence[RecipientGenerator]
    else_: Sequence[RecipientGenerator]

    def __init__(self, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[str, Recipient]) -> bool | Match[str] | None: ...
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> Notification: ...
