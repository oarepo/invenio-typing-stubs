# Written by rpte-stubs. Put changes into stubs.toml, not here. 27ecb97953b0b2a0
from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Any

from invenio_notifications.models import Notification, Recipient
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator

class NotificationBuilder(ABC):
    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]
    type: str

    @classmethod
    @abstractmethod
    def build(cls, **kwargs: Any) -> Notification: ...
    @classmethod
    def resolve_context(cls, notification: Notification) -> Notification: ...
    @classmethod
    def build_recipients(cls, notification: Notification) -> dict[str, Recipient]: ...
    @classmethod
    def filter_recipients(
        cls, notification: Notification, recipients: dict[str, Recipient]
    ) -> dict[str, Recipient]: ...
    @classmethod
    def build_recipient_backends(cls, notification: Notification, recipient: Recipient) -> list[str]: ...
