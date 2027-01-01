# Written by rpte-stubs. Put changes into stubs.toml, not here. b55a9af88453a00c
from collections.abc import Callable
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.services.service import CommunityService
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_records_resources.services.uow import TaskOp as TaskOp
from invenio_requests.tasks import request_moderation as request_moderation

class BaseHandler:
    def create(
        self,
        identity: Identity,
        record: Community | None = None,
        data: dict[str, Any] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self,
        identity: Identity,
        record: Community | None = None,
        data: dict[str, Any] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def delete(
        self,
        identity: Identity,
        data: dict[str, Any] | None = None,
        record: Community | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class UserModerationHandler(BaseHandler):
    @property
    def enabled(self) -> bool: ...
    def run(self, identity: Identity, record: Community | None = None, uow: UnitOfWork | None = None) -> None: ...
    def create(
        self,
        identity: Identity,
        record: Community | None = None,
        data: dict[str, Any] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self,
        identity: Identity,
        record: Community | None = None,
        data: dict[str, Any] | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...

class ContentModerationComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def handler_for(action) -> Callable[..., None]: ...

    create: Callable[..., None]
    update: Callable[..., None]
    delete: Callable[..., None]
