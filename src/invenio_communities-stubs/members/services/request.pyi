# Written by rpte-stubs. Put changes into stubs.toml, not here. 3602b300a459beb0
from collections.abc import Mapping, Sequence

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.members.services.service import MemberService
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import ConditionalLink, EndpointLink
from invenio_records_resources.services.base.links import ExternalLink
from invenio_requests.customizations import RequestType, actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.records.api import Request, RequestEvent
from invenio_requests.services.permissions import PermissionPolicy

def service() -> MemberService: ...
def is_request_created_by_current_user(
    obj: Request | RequestEvent,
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
    obj: Request | RequestEvent,
    vars: dict[
        str, Identity | MembershipRequestRequestType | Request | RequestEvent | str | type[PermissionPolicy] | None
    ],
) -> None: ...
def update_vars_for_community_dashboard_request_view(
    obj: Request | RequestEvent,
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
    needs_context: dict[str, list[str]]
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]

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
    needs_context: dict[str, list[str]]
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]
