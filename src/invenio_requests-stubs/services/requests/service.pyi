# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c629b5b7d24f3a3
from datetime import datetime
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.records.api import Record
from invenio_records_resources.services import (
    RecordService as RecordService,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate
from invenio_records_resources.services.uow import (
    IndexRefreshOp as IndexRefreshOp,
    RecordCommitOp as RecordCommitOp,
    RecordDeleteOp as RecordDeleteOp,
    unit_of_work as unit_of_work,
)
from invenio_requests.customizations.request_types import RequestType
from invenio_requests.records.api import Request
from invenio_requests.services.requests.config import RequestsServiceConfig
from invenio_requests.services.requests.results import RequestItem, RequestList
from invenio_requests.services.schemas import RequestSchema
from invenio_search.engine import dsl as dsl
from werkzeug.local import LocalProxy

from ...customizations import RequestActions as RequestActions
from ...customizations.event_types import CommentEventType as CommentEventType
from ...errors import CannotExecuteActionError as CannotExecuteActionError, RequestLockedError as RequestLockedError
from ...proxies import (
    current_events_service as current_events_service,
    current_request_type_registry as current_request_type_registry,
)
from ...resolvers.registry import ResolverRegistry as ResolverRegistry
from ..results import (
    EntityResolverExpandableField as EntityResolverExpandableField,
    MultiEntityResolverExpandableField as MultiEntityResolverExpandableField,
)

type _JSON = dict[str, Any]

class RequestsService(RecordService):
    config: RequestsServiceConfig  # type: ignore

    @property
    def links_item_tpl(self) -> LinksTemplate: ...
    @property
    def request_type_registry(self) -> LocalProxy: ...
    def _wrap_schema(self, schema: type[RequestSchema]) -> ServiceSchemaWrapper: ...
    @property
    def expandable_fields(self) -> list[EntityResolverExpandableField | MultiEntityResolverExpandableField]: ...
    def create(
        self,
        identity: Identity,
        data: _JSON,
        request_type: RequestType | type[RequestType],
        receiver: dict[str, str] | Any | None,
        creator: dict[str, str] | Record | str | None = None,
        topic: dict[str, str] | Record | None = None,
        expires_at: datetime | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestItem: ...
    def read(self, identity: Identity, id_: str | UUID, expand: bool = False, **kwargs: Any) -> RequestItem: ...
    def update(
        self,
        identity: Identity,
        id_: str | UUID,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestItem: ...
    def delete(self, identity: Identity, id_: str | UUID, uow: UnitOfWork | None = None, **kwargs: Any) -> bool: ...
    def _execute(self, identity: Identity, request: Request, action: str, uow: UnitOfWork) -> None: ...
    def execute_action(
        self,
        identity: Identity,
        id_: str | UUID,
        action: str,
        data: _JSON | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestItem: ...
    def search_user_requests(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestList: ...
    def lock_request(self, identity: Identity, id_: str | UUID, uow: UnitOfWork | None = None) -> None: ...
    def unlock_request(self, identity: Identity, id_: str | UUID, uow: UnitOfWork | None = None) -> None: ...
