# Written by rpte-stubs. Put changes into stubs.toml, not here. 2183c038417fcb05
from collections.abc import Sequence

from invenio_notifications.models import Notification as Notification
from invenio_notifications.registry import EntityResolverRegistry as EntityResolverRegistry
from invenio_notifications.services.builders import NotificationBuilder as NotificationBuilder
from invenio_notifications.services.filters import KeyRecipientFilter as KeyRecipientFilter, RecipientFilter
from invenio_notifications.services.generators import (
    EntityResolve as EntityResolve,
    UserEmailBackend as UserEmailBackend,
)
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_requests.notifications.filters import UserRecipientFilter as UserRecipientFilter
from invenio_requests.records.api import Request, RequestEvent
from invenio_users_resources.notifications.filters import (
    UserPreferencesRecipientFilter as UserPreferencesRecipientFilter,
)
from invenio_users_resources.notifications.generators import (
    EmailRecipient as EmailRecipient,
    IfEmailRecipient as IfEmailRecipient,
)

from .generators import (
    CommentRepliesParticipantsRecipient as CommentRepliesParticipantsRecipient,
    RequestParticipantsRecipient as RequestParticipantsRecipient,
)

class CommentRequestEventCreateNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, request_event: RequestEvent) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class CommentRequestEventReplyNotificationBuilder(CommentRequestEventCreateNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]
