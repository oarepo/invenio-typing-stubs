# Written by rpte-stubs. Put changes into stubs.toml, not here. 1e82ef1a0f3c06d7
from collections.abc import Sequence
from re import Match, Pattern
from typing import Any

from invenio_notifications.models import Notification, Recipient as Recipient
from invenio_notifications.services.generators import (
    ConditionalRecipientGenerator as ConditionalRecipientGenerator,
    RecipientGenerator as RecipientGenerator,
)
from invenio_records.dictutils import dict_lookup as dict_lookup

EMAIL_REGEX: Pattern

def _is_email(entity: dict[str, Any] | str) -> bool | Match: ...

class UserRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...

class EmailRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...

class IfEmailRecipient(ConditionalRecipientGenerator):
    key: str

    def __init__(self, key: str, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[Any, Recipient]) -> bool | Match: ...

class IfUserRecipient(ConditionalRecipientGenerator):
    key: str

    def __init__(self, key: str, then_: Sequence[RecipientGenerator], else_: Sequence[RecipientGenerator]) -> None: ...
    def _condition(self, notification: Notification, recipients: dict[Any, Recipient]) -> bool: ...
