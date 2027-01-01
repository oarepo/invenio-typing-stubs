# Written by rpte-stubs. Put changes into stubs.toml, not here. 45f18ef2717fd2a9
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.generators import RecipientGenerator

def _get_user_id_from_entity(entity_field: dict[str, Any] | str) -> str | None: ...

class RequestParticipantsRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict) -> dict[str, Recipient]: ...

class CommentRepliesParticipantsRecipient(RecipientGenerator):
    key: str
    event_key: str

    def __init__(self, key: str, event_key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict) -> dict[str, Recipient]: ...
