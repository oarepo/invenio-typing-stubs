# Written by rpte-stubs. Put changes into stubs.toml, not here. 142654502ff7ebfd
from collections.abc import Mapping, Sequence
from typing import Any

import invenio_communities.notifications.builders as notifications
from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.proxies import current_communities as current_communities
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_requests.customizations import RequestType as RequestType, actions as actions
from invenio_requests.customizations.actions import RequestAction

from ...notifications.builders import (
    SubComInvCommentNotificationBuilder as SubComInvCommentNotificationBuilder,
    SubComReqCommentNotificationBuilder as SubComReqCommentNotificationBuilder,
)

type _NeedsContext = _NeedsKeys | dict[str, Any]

class AcceptSubcommunity(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class DeclineSubcommunity(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class SubCommunityRequest(RequestType):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    comment_notification_builder: type[SubComReqCommentNotificationBuilder]
    available_actions: Mapping[str, type[RequestAction]]
    needs_context: _NeedsContext | None

class CreateSubcommunityInvitation(actions.CreateAndSubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class AcceptSubcommunityInvitation(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class DeclineSubcommunityInvitation(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class SubCommunityInvitationRequest(RequestType):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    comment_notification_builder: type[SubComInvCommentNotificationBuilder]
    available_actions: Mapping[str, type[RequestAction]]
    needs_context: _NeedsContext | None

def subcommunity_request_type(app: Flask) -> type[SubCommunityRequest]: ...
def subcommunity_invitation_request_type(app: Flask) -> type[SubCommunityInvitationRequest]: ...
