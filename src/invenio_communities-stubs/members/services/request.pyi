# Written by rpte-stubs. Put changes into stubs.toml, not here. 82543c3756aa4a06
from collections.abc import Mapping, Sequence
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.members.services.service import MemberService
from invenio_communities.notifications.builders import (
    CommunityInvitationAcceptNotificationBuilder as CommunityInvitationAcceptNotificationBuilder,
    CommunityInvitationCancelNotificationBuilder as CommunityInvitationCancelNotificationBuilder,
    CommunityInvitationDeclineNotificationBuilder as CommunityInvitationDeclineNotificationBuilder,
    CommunityInvitationExpireNotificationBuilder as CommunityInvitationExpireNotificationBuilder,
    CommunityMembershipRequestAcceptedNotificationBuilder as CommunityMembershipRequestAcceptedNotificationBuilder,
    CommunityMembershipRequestCancelledNotificationBuilder as CommunityMembershipRequestCancelledNotificationBuilder,
    CommunityMembershipRequestDeclinedNotificationBuilder as CommunityMembershipRequestDeclinedNotificationBuilder,
    CommunityMembershipRequestExpiredNotificationBuilder as CommunityMembershipRequestExpiredNotificationBuilder,
)
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_records_resources.records.api import Record
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_records_resources.services import ConditionalLink as ConditionalLink, EndpointLink as EndpointLink
from invenio_requests.customizations import RequestType as RequestType, actions as actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.records.api import Request, RequestEvent
from invenio_requests.services.permissions import PermissionPolicy

from ...communities.services.service import get_cached_community_slug as get_cached_community_slug
from ...proxies import current_communities as current_communities

type _NeedsContext = _NeedsKeys | dict[str, Any]

def service() -> MemberService: ...
def is_request_created_by_current_user(
    obj: Record,
    vars: dict[
        str,
        Identity
        | CommunityInvitation
        | MembershipRequestRequestType
        | Request
        | RequestEvent
        | str
        | type[PermissionPolicy]
        | None,
    ],
) -> bool: ...
def update_vars_for_user_dashboard_request_view(
    obj: Record,
    vars: dict[
        str, Identity | MembershipRequestRequestType | Request | RequestEvent | str | type[PermissionPolicy] | None
    ],
) -> None: ...
def update_vars_for_community_dashboard_request_view(
    obj: Record,
    vars: dict[
        str,
        Identity
        | CommunityInvitation
        | MembershipRequestRequestType
        | Request
        | RequestEvent
        | str
        | type[PermissionPolicy]
        | None,
    ],
) -> None: ...

class AcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class DeclineAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CancelAction(actions.CancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class ExpireAction(actions.ExpireAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CommunityInvitation(RequestType):
    type_id: str
    name: LazyString
    create_action: str
    available_actions: Mapping[str, type[RequestAction]]
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    needs_context: _NeedsContext | None
    links_item: Mapping[str, Any]

class AcceptMembershipRequestAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CancelMembershipRequestAction(actions.CancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class DeclineMembershipRequestAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class ExpireMembershipRequestAction(actions.ExpireAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class MembershipRequestRequestType(RequestType):
    type_id: str
    name: LazyString
    create_action: str
    available_actions: Mapping[str, type[RequestAction]]
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    needs_context: _NeedsContext | None
    links_item: Mapping[str, Any]
