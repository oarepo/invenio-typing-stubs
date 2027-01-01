# Written by rpte-stubs. Put changes into stubs.toml, not here. 3e9fbef3c49db7f4
from collections.abc import Mapping
from typing import Any
from uuid import UUID

from flask_principal import AnonymousIdentity as AnonymousIdentity, Identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_records_resources.services import (
    RecordService as RecordService,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.base.links import (
    ConditionalLink,
    EndpointLink,
    ExternalLink,
    LinksTemplate as LinksTemplate,
)
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services.records.params import PaginationParam as PaginationParam
from invenio_records_resources.services.uow import (
    RecordCommitOp as RecordCommitOp,
    RecordIndexOp as RecordIndexOp,
    unit_of_work as unit_of_work,
)
from invenio_requests.customizations import CommentEventType as CommentEventType
from invenio_requests.customizations.event_types import EventType, LogEventType as LogEventType
from invenio_requests.proxies import current_requests_service as requests_service
from invenio_requests.records.api import Request, RequestEvent
from invenio_requests.services.events.config import RequestEventItem, RequestEventList, RequestEventsServiceConfig
from invenio_requests.services.results import EntityResolverExpandableField as EntityResolverExpandableField
from invenio_requests.services.schemas import RequestEventSchema
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import HasChild, Query

from ...errors import (
    NestedChildrenNotAllowedError as NestedChildrenNotAllowedError,
    RequestEventPermissionError as RequestEventPermissionError,
    RequestLockedError as RequestLockedError,
)
from ...records.api import RequestEventFormat as RequestEventFormat
from ...resolvers.registry import ResolverRegistry as ResolverRegistry

type _JSON = dict[str, Any]
type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class RequestEventsService(RecordService):
    config: RequestEventsServiceConfig  # type: ignore

    def _wrap_schema(self, schema: type[RequestEventSchema]) -> ServiceSchemaWrapper: ...
    @property
    def expandable_fields(self) -> list[EntityResolverExpandableField]: ...
    def links_tpl_factory(self, links: _Links, **context: Any) -> LinksTemplate: ...
    def create(
        self,
        identity: Identity,
        request_id: str | UUID,
        data: _JSON,
        event_type: EventType | type[EventType],
        uow: UnitOfWork | None = None,
        expand: bool = False,
        notify: bool = True,
        parent_id: str | None = None,
        **kwargs: Any,
    ) -> RequestEventItem: ...
    def read(self, identity: Identity, id_: str, expand: bool = False, **kwargs: Any) -> RequestEventItem: ...
    def update(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestEventItem: ...
    def delete(
        self, identity: Identity, id_: str, revision_id: int | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> bool: ...
    def search(
        self,
        identity: Identity,
        request_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        preview_size: int | None = None,
        **kwargs: Any,
    ) -> RequestEventList: ...
    def focused_list(
        self,
        identity: Identity,
        request_id: str | UUID,
        focus_event_id: UUID,
        page_size: int,
        expand: bool = False,
        search_preference: str | None = None,
        preview_size: int | None = None,
    ) -> RequestEventList: ...
    def scan(
        self,
        identity: Identity,
        request_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RequestEventList: ...
    def get_comment_replies(
        self,
        identity: Identity,
        parent_id: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        **kwargs: Any,
    ) -> RequestEventList: ...
    def focused_reply_list(
        self,
        identity: Identity,
        parent_id: str,
        focus_reply_event_id: UUID,
        page_size: int,
        expand: bool = False,
        search_preference: str | None = None,
        params: _JSON | None = None,
    ) -> RequestEventList: ...
    @property
    def request_cls(self) -> type[Request]: ...
    def _get_request(self, request_id: str | UUID) -> Request: ...
    def _get_event(self, event_id: str | UUID, with_deleted: bool = True) -> RequestEvent: ...
    def _get_creator(self, identity: Identity, request: Request | None = None) -> dict[str, str]: ...
    def _timeline_query_child_preview(self, preview_size: int | None) -> HasChild: ...
