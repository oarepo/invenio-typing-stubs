# Written by rpte-stubs. Put changes into stubs.toml, not here. dbbd8da71e3e4c39
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_records_resources.services.uow import RecordCommitOp as RecordCommitOp
from invenio_requests.customizations import actions as actions
from invenio_requests.customizations.actions import RequestAction

from ..notifications.builders import (
    CommunityInclusionAcceptNotificationBuilder as CommunityInclusionAcceptNotificationBuilder,
    CommunityInclusionCancelNotificationBuilder as CommunityInclusionCancelNotificationBuilder,
    CommunityInclusionDeclineNotificationBuilder as CommunityInclusionDeclineNotificationBuilder,
    CommunityInclusionExpireNotificationBuilder as CommunityInclusionExpireNotificationBuilder,
)
from ..proxies import current_rdm_records_service as service
from ..services.errors import InvalidAccessRestrictions as InvalidAccessRestrictions
from .base import ReviewRequest as ReviewRequest
from .community_inclusion import is_access_restriction_valid as is_access_restriction_valid

type _NeedsContext = _NeedsKeys | dict[str, Any]

class SubmitAction(actions.SubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class AcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork, **kwargs: Any) -> None: ...

class DeclineAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CancelAction(actions.CancelAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class ExpireAction(actions.ExpireAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class CommunitySubmission(ReviewRequest):
    type_id: str
    name: LazyString
    block_publish: bool
    set_as_default: bool
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    resolve_topic_needs: bool
    needs_context: _NeedsContext | None
    available_actions: Mapping[str, type[RequestAction]]

def get_request_type(app: Flask) -> type[CommunitySubmission]: ...
