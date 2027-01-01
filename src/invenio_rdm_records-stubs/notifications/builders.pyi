# Written by rpte-stubs. Put changes into stubs.toml, not here. 1115f35cd959713a
from collections.abc import Sequence

from flask_principal import Identity
from invenio_communities.notifications.generators import CommunityMembersRecipient as CommunityMembersRecipient
from invenio_notifications.models import Notification as Notification
from invenio_notifications.registry import EntityResolverRegistry as EntityResolverRegistry
from invenio_notifications.services.builders import NotificationBuilder as NotificationBuilder
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators import (
    EntityResolve as EntityResolve,
    UserEmailBackend as UserEmailBackend,
)
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_rdm_records.records.api import RDMRecord
from invenio_requests.notifications.filters import UserRecipientFilter as UserRecipientFilter
from invenio_requests.records.api import Request
from invenio_users_resources.notifications.filters import (
    UserPreferencesRecipientFilter as UserPreferencesRecipientFilter,
)
from invenio_users_resources.notifications.generators import (
    EmailRecipient as EmailRecipient,
    IfUserRecipient as IfUserRecipient,
    UserRecipient as UserRecipient,
)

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
