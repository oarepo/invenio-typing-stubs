# Written by rpte-stubs. Put changes into stubs.toml, not here. afe9f246527c96b7
from typing import Any

from flask_principal import Identity
from invenio_accounts.models import Role as Role
from invenio_db.uow import UnitOfWork
from invenio_i18n import gettext as _
from invenio_records_resources.services.uow import unit_of_work as unit_of_work
from invenio_requests.customizations.user_moderation.user_moderation import (
    UserModerationRequest as UserModerationRequest,
)
from invenio_requests.proxies import current_request_type_registry as current_request_type_registry
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.services.requests.service import RequestsService
from invenio_requests.services.user_moderation.errors import OpenRequestAlreadyExists as OpenRequestAlreadyExists
from invenio_search.engine import dsl as dsl

from ..results import EntityResolverExpandableField as EntityResolverExpandableField

type _JSON = dict[str, Any]

class UserModerationRequestService:
    requests_service: RequestsService

    def __init__(self, requests_service: RequestsService) -> None: ...
    @property
    def request_type_cls(self) -> UserModerationRequest: ...
    def _exists(self, identity: Identity, user_id: int | str) -> str | None: ...
    def _create_request(
        self, identity: Identity, user_id: int | str, creator: str, receiver: str, data: _JSON, uow: UnitOfWork
    ) -> RequestItem: ...
    def request_moderation(
        self,
        identity: Identity,
        user_id: int | str,
        data: _JSON | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> RequestItem: ...
    @property
    def expandable_fields(self) -> list[EntityResolverExpandableField]: ...
