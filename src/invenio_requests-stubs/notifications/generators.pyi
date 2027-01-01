# Written by rpte-stubs. Put changes into stubs.toml, not here. 06ccfde183757f8a
from typing import Any

from invenio_access.permissions import system_identity as system_identity
from invenio_notifications.models import Notification, Recipient as Recipient
from invenio_notifications.services.generators import RecipientGenerator as RecipientGenerator
from invenio_records.dictutils import dict_lookup as dict_lookup
from invenio_search.engine import dsl as dsl
from invenio_users_resources.proxies import current_users_service as current_users_service

from ..proxies import current_events_service as current_events_service

def _get_user_id_from_entity(entity_field: dict[str, Any] | str) -> str | None: ...

class RequestParticipantsRecipient(RecipientGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...

class CommentRepliesParticipantsRecipient(RecipientGenerator):
    key: str
    event_key: str

    def __init__(self, key: str, event_key: str) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...
