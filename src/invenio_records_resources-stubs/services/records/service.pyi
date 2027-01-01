# Written by rpte-stubs. Put changes into stubs.toml, not here. 372d8bfa97691ca9
from collections.abc import Iterator
from typing import Any

from flask_principal import Identity
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_indexer.api import RecordIndexer
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records.errors import RecordsError as RecordsError
from invenio_records_permissions.api import permission_filter as permission_filter
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.base.config import ServiceConfig
from invenio_records_resources.services.errors import (
    PermissionDeniedError as PermissionDeniedError,
    RecordPermissionDeniedError as RecordPermissionDeniedError,
)
from invenio_records_resources.services.records.components.base import ServiceComponent
from invenio_records_resources.services.records.config import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.records.results import (
    ExpandableField,
    RecordBulkItem,
    RecordBulkList,
    RecordItem,
    RecordList,
)
from invenio_search import current_search_client as current_search_client
from invenio_search.api import RecordsSearchV2
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query, Terms
from opensearch_dsl.response import Response

from ..base import LinksTemplate as LinksTemplate, Service as Service
from ..errors import RevisionIdMismatchError as RevisionIdMismatchError
from ..uow import (
    RecordBulkIndexOp as RecordBulkIndexOp,
    RecordCommitOp as RecordCommitOp,
    RecordDeleteOp as RecordDeleteOp,
    unit_of_work as unit_of_work,
)
from .schema import ServiceSchemaWrapper as ServiceSchemaWrapper

type _JSON = dict[str, Any]

class RecordIndexerMixin:
    @property
    def indexer(self) -> RecordIndexer: ...
    def record_to_index(self, record: Record) -> str: ...

class RecordService(Service, RecordIndexerMixin):
    _schema: ServiceSchemaWrapper | None
    config: RecordServiceConfig | type[RecordServiceConfig]  # type: ignore

    def __init__(self, config: ServiceConfig | type[RecordServiceConfig]) -> None: ...
    @property
    def schema(self) -> ServiceSchemaWrapper: ...
    @property
    def components(self) -> Iterator[ServiceComponent]: ...
    @property
    def record_cls(self) -> Any: ...
    @property
    def links_item_tpl(self) -> LinksTemplate: ...
    @property
    def expandable_fields(self) -> list[ExpandableField]: ...
    def check_revision_id(self, record: Record, expected_revision_id: int | None) -> None: ...
    def create_search(
        self,
        identity: Identity,
        record_cls: type[Record],
        search_opts: type[SearchOptions],
        permission_action: str | None = "read",
        preference: str | None = None,
        extra_filter: Query | None = None,
        versioning: bool = True,
    ) -> RecordsSearchV2: ...
    def search_request(
        self,
        identity: Identity,
        params: _JSON,
        record_cls: type[Record],
        search_opts: type[SearchOptions],
        preference: str | None = None,
        extra_filter: Query | None = None,
        permission_action: str | None = "read",
        versioning: bool = True,
    ) -> RecordsSearchV2: ...
    def _search(
        self,
        action: str,
        identity: Identity,
        params: _JSON,
        search_preference: str | None,
        record_cls: type[Record] | None = None,
        search_opts: type[SearchOptions] | None = None,
        extra_filter: Query | None = None,
        permission_action: str | None = "read",
        versioning: bool = True,
        **kwargs: Any,
    ) -> RecordsSearchV2: ...
    def search(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RecordList: ...
    def scan(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RecordList: ...
    def reindex(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        search_query: Query | None = None,
        extra_filter: Terms | None = None,
        **kwargs: Any,
    ) -> bool: ...
    def create(
        self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None, expand: bool = False, **kwargs: Any
    ) -> RecordItem: ...
    def _create(
        self,
        record_cls: type[Record],
        identity: Identity,
        data: _JSON,
        raise_errors: bool = True,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RecordItem: ...
    def read(
        self, identity: Identity, id_: Any, expand: bool = False, action: str = "read", **kwargs: Any
    ) -> RecordItem: ...
    def exists(self, identity: Identity, id_: Any, **kwargs: Any) -> bool: ...
    def _read_many(
        self,
        identity: Identity,
        search_query: Query,
        fields: list[str] | None = None,
        max_records: int = 150,
        record_cls: type[Record] | None = None,
        search_opts: type[SearchOptions] | None = None,
        extra_filter: Query | None = None,
        preference: str | None = None,
        sort: str | None = None,
        **kwargs: Any,
    ) -> Response: ...
    def read_many(
        self, identity: Identity, ids: list[str], fields: list[str] | None = None, **kwargs: Any
    ) -> RecordList: ...
    def read_all(self, identity: Identity, fields: list[str], max_records: int = 150, **kwargs: Any) -> RecordList: ...
    def update(
        self,
        identity: Identity,
        id_: Any,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RecordItem: ...
    def delete(
        self, identity: Identity, id_: Any, revision_id: int | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> bool: ...
    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
    def on_relation_update(
        self,
        identity: Identity,
        record_type: str,
        records_info: list[tuple[int, str, int]],
        notif_time: str,
        limit: int = 100,
    ) -> bool: ...
    def create_or_update_many(
        self, identity: Identity, data: list[tuple[str, _JSON]], uow: UnitOfWork | None = None
    ) -> RecordBulkList: ...
    def result_item(self, *args: Any, **kwargs: Any) -> RecordItem: ...
    def result_list(self, *args: Any, **kwargs: Any) -> RecordList: ...
    def result_bulk_item(self, *args: Any, **kwargs: Any) -> RecordBulkItem: ...
    def result_bulk_list(self, *args: Any, **kwargs: Any) -> RecordBulkList: ...
