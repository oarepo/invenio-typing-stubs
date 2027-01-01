# Written by rpte-stubs. Put changes into stubs.toml, not here. 12545c209f549667
from collections.abc import Sequence

from invenio_notifications.models import Notification
from invenio_notifications.services.builders import NotificationBuilder
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_requests.records.api import Request, RequestEvent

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
