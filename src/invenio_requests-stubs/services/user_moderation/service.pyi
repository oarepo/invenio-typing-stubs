# Written by rpte-stubs. Put changes into stubs.toml, not here. 3665671b04200fef
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_requests.customizations.user_moderation.user_moderation import UserModerationRequest
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.services.requests.service import RequestsService

from ..results import EntityResolverExpandableField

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
