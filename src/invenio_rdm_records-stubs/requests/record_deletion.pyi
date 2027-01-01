# Written by rpte-stubs. Put changes into stubs.toml, not here. 79ba4e287d1dafed
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.requests.base import BaseRequest
from invenio_requests.customizations import actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.services.requests.results import RequestList
from marshmallow.fields import Field

class CreateAction(actions.CreateAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...
    def _get_existing_requests(self, record: RDMRecord) -> RequestList: ...
    def _verify_removal_reason(self) -> None: ...

class AcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork, **kwargs: Any) -> None: ...

class DeclineAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork, **kwargs: Any) -> None: ...

class RecordDeletion(BaseRequest):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    receiver_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    needs_context: dict[str, str]
    resolve_topic_needs: bool
    available_actions: Mapping[str, type[RequestAction]]
    payload_schema: Mapping[str, Field]

def get_request_type(app: Flask) -> type[RecordDeletion]: ...
