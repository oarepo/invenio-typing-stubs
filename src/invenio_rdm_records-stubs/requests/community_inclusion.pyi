# Written by rpte-stubs. Put changes into stubs.toml, not here. 2c2f5e6c6acc5deb
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_rdm_records.notifications.builders import (
    CommunityInclusionAcceptNotificationBuilder as CommunityInclusionAcceptNotificationBuilder,
)
from invenio_rdm_records.requests.base import BaseRequest as BaseRequest
from invenio_rdm_records.services.errors import InvalidAccessRestrictions as InvalidAccessRestrictions
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_records_resources.services.uow import RecordIndexOp as RecordIndexOp
from invenio_requests.customizations import actions as actions
from invenio_requests.customizations.actions import RequestAction

from ..proxies import current_rdm_records_service as service
from ..requests.base import BaseRequest as BaseRequest
from ..services.errors import InvalidAccessRestrictions as InvalidAccessRestrictions

type _NeedsContext = _NeedsKeys | dict[str, Any]

def is_access_restriction_valid(record: Draft | Record, community: Community) -> bool: ...

class SubmitAction(actions.SubmitAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class AcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork, **kwargs: Any) -> None: ...

class CommunityInclusion(BaseRequest):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    needs_context: _NeedsContext | None
    resolve_topic_needs: bool
    available_actions: Mapping[str, type[RequestAction]]

def get_request_type(app: Flask) -> type[CommunityInclusion]: ...
