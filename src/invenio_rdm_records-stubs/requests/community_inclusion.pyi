# Written by rpte-stubs. Put changes into stubs.toml, not here. c551364b1f97c548
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.requests.base import BaseRequest
from invenio_requests.customizations import actions
from invenio_requests.customizations.actions import RequestAction

from ..requests.base import BaseRequest

def is_access_restriction_valid(record: RDMDraft | RDMRecord, community: Community) -> bool: ...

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
    needs_context: dict[str, Any]
    resolve_topic_needs: bool
    available_actions: Mapping[str, type[RequestAction]]

def get_request_type(app: Flask) -> type[CommunityInclusion]: ...
