# Written by rpte-stubs. Put changes into stubs.toml, not here. bfdeb27734ccf1a8
from collections.abc import Sequence

from flask_principal import Identity
from invenio_notifications.models import Notification
from invenio_notifications.services.builders import NotificationBuilder
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_requests.records.api import Request, RequestEvent

class BaseNotificationBuilder(NotificationBuilder):
    context: Sequence[ContextGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class CommunityInvitationNotificationBuilder(BaseNotificationBuilder): ...

class CommunityInvitationSubmittedNotificationBuilder(CommunityInvitationNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, role: str, message: str | None = None) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityInvitationAcceptNotificationBuilder(CommunityInvitationNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityInvitationCancelNotificationBuilder(CommunityInvitationNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityInvitationDeclineNotificationBuilder(CommunityInvitationNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityInvitationExpireNotificationBuilder(CommunityInvitationNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityMembershipRequestNotificationBuilder(BaseNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, message: str | None = None) -> Notification: ...

class CommunityMembershipRequestSubmittedNotificationBuilder(CommunityMembershipRequestNotificationBuilder):
    type: str

    @classmethod
    def build(cls, request: Request, role: str, message: str | None = None) -> Notification: ...

    recipients: Sequence[RecipientGenerator]

class CommunityMembershipRequestCancelledNotificationBuilder(CommunityMembershipRequestNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]

class CommunityMembershipRequestAcceptedNotificationBuilder(CommunityMembershipRequestNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]

class CommunityMembershipRequestDeclinedNotificationBuilder(CommunityMembershipRequestNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]

class CommunityMembershipRequestExpiredNotificationBuilder(CommunityMembershipRequestNotificationBuilder):
    type: str
    recipients: Sequence[RecipientGenerator]

class SubCommunityBuilderBase(BaseNotificationBuilder):
    type: str
    context: Sequence[ContextGenerator]

    @classmethod
    def build(cls, identity: Identity, request: Request) -> Notification: ...

    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]

class SubCommunityCreate(SubCommunityBuilderBase):
    type: str
    recipient_filters: Sequence[RecipientFilter]

class SubCommunityAccept(SubCommunityBuilderBase):
    type: str

class SubCommunityDecline(SubCommunityBuilderBase):
    type: str

class SubComInvitationBuilderBase(SubCommunityBuilderBase):
    type: str
    context: Sequence[ContextGenerator]

class SubComInvitationCreate(SubComInvitationBuilderBase):
    type: str
    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]

class SubComInvitationAccept(SubComInvitationBuilderBase):
    type: str
    recipient_filters: Sequence[RecipientFilter]

class SubComInvitationDecline(SubComInvitationBuilderBase):
    type: str
    recipient_filters: Sequence[RecipientFilter]

class SubComInvitationExpire(SubComInvitationBuilderBase):
    type: str
    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]

class SubComCommentNotificationBuilderBase(SubCommunityBuilderBase):
    context: Sequence[ContextGenerator]

    @classmethod
    def build(cls, request: Request, request_event: RequestEvent) -> Notification: ...

    recipient_filters: Sequence[RecipientFilter]

class SubComReqCommentNotificationBuilder(SubComCommentNotificationBuilderBase):
    type: str

class SubComInvCommentNotificationBuilder(SubComCommentNotificationBuilderBase):
    type: str
