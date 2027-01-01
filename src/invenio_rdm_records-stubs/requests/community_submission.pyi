# Written by rpte-stubs. Put changes into stubs.toml, not here. 414568e9a1a0e3e4
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_requests.customizations import actions
from invenio_requests.customizations.actions import RequestAction

from .base import ReviewRequest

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
    needs_context: dict[str, Any]
    available_actions: Mapping[str, type[RequestAction]]

def get_request_type(app: Flask) -> type[CommunitySubmission]: ...
