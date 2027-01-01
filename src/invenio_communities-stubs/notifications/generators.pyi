# Written by rpte-stubs. Put changes into stubs.toml, not here. cc73ccf9f46d0452
from typing import Any

from invenio_access.permissions import system_identity as system_identity
from invenio_communities.proxies import current_communities as current_communities
from invenio_notifications.models import Notification, Recipient as Recipient
from invenio_notifications.services.generators import RecipientGenerator as RecipientGenerator
from invenio_records.dictutils import dict_lookup as dict_lookup
from invenio_search.engine import dsl as dsl
from invenio_users_resources.proxies import (
    current_groups_service as current_groups_service,
    current_users_service as current_users_service,
)

class CommunityMembersRecipient(RecipientGenerator):
    key: str
    roles: list[str]

    def __init__(self, key: str, roles: list[str] | None = None) -> None: ...
    def __call__(self, notification: Notification, recipients: dict[Any, Recipient]) -> dict[str, Recipient]: ...
