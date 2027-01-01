# Written by rpte-stubs. Put changes into stubs.toml, not here. d19c3dfdca4fe5f0
from collections.abc import Generator, Mapping, Sequence
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_indexer.api import RecordIndexer
from invenio_records_resources.services import RecordServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.results import RecordItem, RecordList
from invenio_requests.customizations.request_types import RequestType
from marshmallow.schema import Schema

from ...records.api import Request, RequestEvent
from ..permissions import PermissionPolicy

type _JSON = dict[str, Any]
type _Link = ExternalLink | EndpointLink | ConditionalLink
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
    def hits(self) -> Generator[_JSON, None, None]: ...

class ParentChildRecordIndexer(RecordIndexer):
    def _prepare_record(
        self, record: RequestEvent, index: str, arguments: dict[str, bool | str] | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

def request_event_anchor(
    _: Request | RequestEvent,
    vars: dict[str, Identity | RequestType | Request | RequestEvent | str | type[PermissionPolicy] | UUID | None],
) -> str | None: ...

class RequestEventsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    request_cls: type[Request]
    permission_policy_cls: FromConfig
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
