# Written by rpte-stubs. Put changes into stubs.toml, not here. 8bc6ec51d1e3afbe
from collections.abc import Mapping, Sequence

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_requests.customizations import RequestType, actions
from invenio_requests.customizations.actions import RequestAction

from ...notifications.builders import SubComInvCommentNotificationBuilder, SubComReqCommentNotificationBuilder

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
    needs_context: dict[str, list[str]]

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
    needs_context: dict[str, list[str]]

def subcommunity_request_type(app: Flask) -> type[SubCommunityRequest]: ...
def subcommunity_invitation_request_type(app: Flask) -> type[SubCommunityInvitationRequest]: ...
