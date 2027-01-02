# Written by rpte-stubs. Put changes into stubs.toml, not here. cbaf4bae8699acf0
from collections.abc import Mapping, Sequence
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import gettext as t, lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_rdm_records.notifications.builders import (
    GuestAccessRequestAcceptNotificationBuilder as GuestAccessRequestAcceptNotificationBuilder,
    GuestAccessRequestCancelNotificationBuilder as GuestAccessRequestCancelNotificationBuilder,
    GuestAccessRequestDeclineNotificationBuilder as GuestAccessRequestDeclineNotificationBuilder,
    GuestAccessRequestSubmitNotificationBuilder as GuestAccessRequestSubmitNotificationBuilder,
    GuestAccessRequestSubmittedNotificationBuilder as GuestAccessRequestSubmittedNotificationBuilder,
    UserAccessRequestAcceptNotificationBuilder as UserAccessRequestAcceptNotificationBuilder,
    UserAccessRequestCancelNotificationBuilder as UserAccessRequestCancelNotificationBuilder,
    UserAccessRequestDeclineNotificationBuilder as UserAccessRequestDeclineNotificationBuilder,
    UserAccessRequestSubmitNotificationBuilder as UserAccessRequestSubmitNotificationBuilder,
)
from invenio_rdm_records.requests.base import BaseRequest as BaseRequest
from invenio_rdm_records.services.permissions import RDMRequestsPermissionPolicy
from invenio_records_resources.records.api import Record
from invenio_records_resources.services import ConditionalLink as ConditionalLink, EndpointLink as EndpointLink
from invenio_requests import current_events_service as current_events_service
from invenio_requests.customizations import actions as actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.customizations.event_types import CommentEventType as CommentEventType
from invenio_requests.records.api import Request, RequestEvent
from invenio_requests.services.events.config import request_event_anchor as request_event_anchor
from marshmallow import validates
from marshmallow.fields import Field
from marshmallow.schema import Schema
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

from ...proxies import current_rdm_records_service as service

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
    request: Record,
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
    links_item: Mapping[str, Any]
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
    links_item: Mapping[str, Any]
    payload_schema_cls: type[Schema]

    @classmethod
    def _create_payload_cls(cls) -> None: ...
    @validates("secret_link_expiration")
    def _validate_days(self, value: str) -> None: ...

    available_actions: Mapping[str, type[RequestAction]]
    payload_schema: Mapping[str, Field]
