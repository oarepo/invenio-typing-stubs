# Written by rpte-stubs. Put changes into stubs.toml, not here. b4a65e1b0029c580
from collections.abc import Mapping, Sequence

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_requests.customizations import RequestType as RequestType, actions as actions
from invenio_requests.customizations.actions import RequestAction
from invenio_users_resources.proxies import current_users_service as current_users_service

class DeclineUserAction(actions.DeclineAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class AcceptUserAction(actions.AcceptAction):
    def execute(self, identity: Identity, uow: UnitOfWork) -> None: ...

class UserModerationRequest(RequestType):
    type_id: str
    name: LazyString
    creator_can_be_none: bool
    topic_can_be_none: bool
    allowed_creator_ref_types: Sequence[str]
    allowed_receiver_ref_types: Sequence[str]
    allowed_topic_ref_types: Sequence[str]
    available_actions: Mapping[str, type[RequestAction]]
