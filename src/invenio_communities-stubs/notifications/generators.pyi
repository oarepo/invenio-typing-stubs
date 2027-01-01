# Written by rpte-stubs. Put changes into stubs.toml, not here. 16916eb7901b6fec
from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.generators import RecipientGenerator

class CommunityMembersRecipient(RecipientGenerator):
    key: str
    roles: list[str]

    def __init__(self, key: str, roles: list[str] | None = None) -> None: ...
    def __call__(self, notification: Notification, recipients: dict) -> dict[str, Recipient]: ...
