# Written by rpte-stubs. Put changes into stubs.toml, not here. 618b3c9d10c79670
from collections.abc import Iterator, Mapping, Sequence
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.records.api import Record
from invenio_records_resources.services import (
    RecordServiceConfig as RecordServiceConfig,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList
from invenio_requests.customizations.request_types import RequestType
from marshmallow.schema import Schema

from ...proxies import current_request_files_service as current_request_files_service
from ...records.api import Request as Request, RequestEvent as RequestEvent, RequestFile as RequestFile
from ...services.links import (
    RequestSingleCommentEndpointLink as RequestSingleCommentEndpointLink,
    RequestTypeDependentEndpointLink as RequestTypeDependentEndpointLink,
)
from ..permissions import PermissionPolicy as PermissionPolicy
from ..schemas import RequestEventSchema as RequestEventSchema

type _JSON = dict[str, Any]
type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

def _expand_files_for_projections(projections: list[dict[str, Any]], request: Request, identity: Identity) -> None: ...

class RequestEventItem(RecordItem):
    _request: Request
    _data: dict[str, Any] | None
    _record: RequestEvent

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @property
    def id(self) -> UUID: ...
    @property
    def data(self) -> _JSON: ...

class RequestEventList(RecordList):
    _request: Request

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def to_dict(self) -> _JSON: ...
    def _expand_children_fields(self, hits: list[dict[str, Any]]) -> None: ...
    def _batch_expand_file_details(self, hits: list[dict[str, Any]]) -> None: ...
    @property
    def hits(self) -> Iterator[_JSON]: ...

class ParentChildRecordIndexer(RecordIndexer):
    def _prepare_record(
        self, record: RequestEvent, index: str, arguments: dict[str, bool | str] | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

def request_event_anchor(
    _: Record,
    vars: dict[str, Identity | RequestType | Request | RequestEvent | str | type[PermissionPolicy] | UUID | None],
) -> str | None: ...

class RequestEventsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    request_cls: type[Request]
    permission_policy_cls: type[BasePermissionPolicy]
    schema: type[Schema] | None
    record_cls: type[RequestEvent]
    result_item_cls: type[RequestEventItem]
    result_list_cls: type[RequestEventList]
    indexer_queue_name: str
    indexer_cls: type[ParentChildRecordIndexer]
    links_item: _Links
    links_search: _Links
    links_replies: _Links
    components: Sequence[type[BaseServiceComponent]]
