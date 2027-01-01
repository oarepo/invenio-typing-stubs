# Written by rpte-stubs. Put changes into stubs.toml, not here. 0166efb9bce2a8b7
from collections.abc import Sequence

from flask_principal import Identity
from invenio_notifications.models import Notification
from invenio_notifications.services.builders import NotificationBuilder
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_rdm_records.records.api import RDMRecord
from invenio_requests.records.api import Request

class CommunityInclusionNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class CommunityInclusionSubmittedNotificationBuilder(CommunityInclusionNotificationBuilder):
    type: str

class GuestAccessRequestTokenCreateNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, record: RDMRecord, email: str, verify_url: str) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GuestAccessRequestDeclineNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GuestAccessRequestCancelNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, identity: Identity) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GuestAccessRequestSubmittedNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GuestAccessRequestSubmitNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GuestAccessRequestAcceptNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, access_url: str) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class UserAccessRequestDeclineNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class UserAccessRequestCancelNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, identity: Identity) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class UserAccessRequestSubmitNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class UserAccessRequestAcceptNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class GrantUserAccessNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(
        cls, record: RDMRecord, user: dict[str, str], permission: str, message: str | None = None
    ) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class CommunityInclusionActionNotificationBuilder(NotificationBuilder):
    @classmethod
    def build(cls, identity: Identity, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class CommunityInclusionAcceptNotificationBuilder(CommunityInclusionActionNotificationBuilder):
    type: str

class CommunityInclusionCancelNotificationBuilder(CommunityInclusionActionNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]

class CommunityInclusionDeclineNotificationBuilder(CommunityInclusionActionNotificationBuilder):
    type: str

class CommunityInclusionExpireNotificationBuilder(CommunityInclusionActionNotificationBuilder):
    type: str
    context: Sequence[ContextGenerator]

class RecordDeletionActionNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class RecordDeletionAcceptNotificationBuilder(RecordDeletionActionNotificationBuilder):
    type: str

class RecordDeletionDeclineNotificationBuilder(RecordDeletionActionNotificationBuilder):
    type: str
