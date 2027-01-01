# Written by rpte-stubs. Put changes into stubs.toml, not here. 2f20d7f27418839b
from collections.abc import Callable

from invenio_notifications.backends.base import NotificationBackend
from invenio_notifications.services.builders import NotificationBuilder
from invenio_records_resources.references.entity_resolvers.base import EntityResolver

NOTIFICATIONS_BACKENDS: dict[str, NotificationBackend]
NOTIFICATIONS_BUILDERS: dict[str, type[NotificationBuilder]]
NOTIFICATIONS_ENTITY_RESOLVERS: list[EntityResolver]
NOTIFICATIONS_SETTINGS_VIEW_FUNCTION: Callable[[], str] | None
NOTIFICATIONS_GROUP_EMAIL_DOMAIN: str | None
