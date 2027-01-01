# Written by rpte-stubs. Put changes into stubs.toml, not here. 9d7f245b7aabb803
from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Any

from invenio_notifications.models import Notification, Recipient

class RecipientGenerator(ABC):
    @abstractmethod
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> Any: ...

class ConditionalRecipientGenerator(RecipientGenerator):
    then_: Sequence[RecipientGenerator]
    else_: Sequence[RecipientGenerator]

    def __init__(self, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[Any, Recipient]) -> Any | None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> Notification: ...
