# Written by rpte-stubs. Put changes into stubs.toml, not here. d222e4996e0c4995
from collections.abc import Mapping, Sequence
from typing import Any

from flask.app import Flask
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.proxies import current_rdm_records_service as records_service
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.requests.base import BaseRequest as BaseRequest
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_records_resources.services.uow import ModelCommitOp as ModelCommitOp
from invenio_requests.customizations import actions as actions
from invenio_requests.customizations.actions import RequestAction
from invenio_requests.proxies import current_requests_service as current_requests_service
from invenio_requests.services.requests.results import RequestList
from invenio_search.api import dsl as dsl
from marshmallow.fields import Field

type _NeedsContext = _NeedsKeys | dict[str, Any]

class CreateAction(actions.CreateAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...
    def _get_existing_requests(self, record: RDMRecord) -> RequestList: ...

class AcceptAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork, **kwargs: Any) -> None: ...

class FileModification(BaseRequest):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    receiver_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    needs_context: _NeedsContext | None
    resolve_topic_needs: bool
    available_actions: Mapping[str, type[RequestAction]]
    payload_schema: Mapping[str, Field]

    def _update_link_config(self, **context_vars: str) -> dict[str, str]: ...

def get_request_type(app: Flask) -> type[FileModification]: ...
