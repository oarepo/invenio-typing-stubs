# Written by rpte-stubs. Put changes into stubs.toml, not here. 19e3eb29b3cacc15
from collections.abc import Mapping, Sequence

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.requests.base import BaseRequest
from invenio_rdm_records.services.permissions import RDMRequestsPermissionPolicy
from invenio_records_resources.services import ConditionalLink, EndpointLink
from invenio_records_resources.services.base.links import ExternalLink
from invenio_requests.customizations import actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.records.api import Request, RequestEvent
from marshmallow import validates
from marshmallow.fields import Field
from marshmallow.schema import Schema

class UserSubmitAction(actions.SubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class UserCancelAction(actions.CancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class UserDeclineAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class GuestCancelAction(actions.CancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class GuestDeclineAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class GuestSubmitAction(actions.SubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class GuestAcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class UserAcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

def _is_created_by_current_user(
    request: Request | RequestEvent,
    vars: dict[
        str, Identity | GuestAccessRequest | Request | RequestEvent | str | type[RDMRequestsPermissionPolicy] | None
    ],
) -> bool: ...

class UserAccessRequest(BaseRequest):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]
    available_actions: Mapping[str, type[RequestAction]]
    payload_schema: Mapping[str, Field]

class GuestAccessRequest(BaseRequest):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    links_item: Mapping[str, ConditionalLink | EndpointLink | ExternalLink]
    payload_schema_cls: type[Schema]

    @classmethod
    def _create_payload_cls(cls) -> None: ...
    @validates("secret_link_expiration")
    def _validate_days(self, value: str) -> None: ...

    available_actions: Mapping[str, type[RequestAction]]
    payload_schema: Mapping[str, Field]
