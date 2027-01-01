# Written by rpte-stubs. Put changes into stubs.toml, not here. 59b59499b2fc090b
from collections.abc import Iterator
from typing import Any

from flask_principal import Identity
from flask_sqlalchemy.pagination import Pagination as _Pagination, QueryPagination
from invenio_oaiserver.models import OAISet
from invenio_rdm_records.oaiserver.services.services import OAIPagination, OAIPMHServerService
from invenio_records_resources.pagination import Pagination as Pagination
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.base.results import (
    ServiceItemResult as ServiceItemResult,
    ServiceListResult as ServiceListResult,
)
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper

type _JSON = dict[str, Any]

class BaseServiceItemResult(ServiceItemResult):
    _identity: Identity
    _item: OAISet
    _schema: ServiceSchemaWrapper
    _links_tpl: LinksTemplate
    _data: dict[str, Any] | None

    def __init__(
        self,
        service: OAIPMHServerService,
        identity: Identity,
        item: OAISet,
        links_tpl: LinksTemplate,
        schema: ServiceSchemaWrapper | None = None,
    ) -> None: ...
    @property
    def links(self) -> dict[str, str]: ...
    @property
    def data(self) -> dict[str, Any]: ...
    def to_dict(self) -> _JSON: ...

class BaseServiceListResult(ServiceListResult):
    _identity: Identity
    _results: QueryPagination | OAIPagination
    _service: OAIPMHServerService
    _schema: ServiceSchemaWrapper
    _params: dict[str, Any] | None
    _links_tpl: LinksTemplate | None
    _links_item_tpl: LinksTemplate | None

    def __init__(
        self,
        service: OAIPMHServerService,
        identity: Identity,
        results: _Pagination,
        params: _JSON | None = None,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
    ) -> None: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[dict[str, Any]]: ...
    @property
    def total(self) -> int: ...
    @property
    def hits(self) -> Iterator[dict[str, Any]]: ...
    @property
    def pagination(self) -> Pagination: ...
    def to_dict(self) -> _JSON: ...

class OAISetItem(BaseServiceItemResult): ...
class OAISetList(BaseServiceListResult): ...
class OAIMetadataFormatItem(BaseServiceItemResult): ...
class OAIMetadataFormatList(BaseServiceListResult): ...
