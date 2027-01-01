# Written by rpte-stubs. Put changes into stubs.toml, not here. a0cd435e1a5a08b1
from collections.abc import Sequence
from re import Match, Pattern
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.generators import ConditionalRecipientGenerator, RecipientGenerator

EMAIL_REGEX: Pattern

def _is_email(entity: dict[str, Any] | str) -> bool | Match: ...

class UserRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[int | str, Recipient]) -> dict[str, Recipient]: ...

class EmailRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[str, Recipient]) -> dict[str, Recipient]: ...

class IfEmailRecipient(ConditionalRecipientGenerator):
    key: str

    def __init__(self, key: str, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[str, Recipient]) -> bool | Match: ...

class IfUserRecipient(ConditionalRecipientGenerator):
    key: str

    def __init__(self, key: str, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[str, Recipient]) -> bool: ...
