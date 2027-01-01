# Written by rpte-stubs. Put changes into stubs.toml, not here. cd816df6b1cba91b
from abc import ABC, abstractmethod
from collections.abc import Generator, Iterator
from typing import Any

from flask_principal import Identity
from flask_sqlalchemy.model import Model
from flask_sqlalchemy.pagination import QueryPagination
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.base.links import LinksTemplate, NestedLinks
from invenio_records_resources.services.base.results import ServiceBulkItemResult, ServiceBulkListResult
from invenio_records_resources.services.base.service import Service
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_records_resources.services.records.service import RecordService
from opensearch_dsl.response import Response
from opensearch_dsl.response.hit import Hit

from ...pagination import Pagination
from ..base import ServiceItemResult, ServiceListResult

type _JSON = dict[str, Any]

class RecordItem(ServiceItemResult):
    _identity: Identity
    _links_tpl: LinksTemplate | None
    _record: Any
    _service: FileService | RecordService
    _schema: ServiceSchemaWrapper
    _fields_resolver: FieldsResolver
    _expand: bool | dict[str, Any]
    _nested_links_item: list[NestedLinks] | None
    _data: dict[str, Any] | None

    def __init__(
        self,
        service: FileService | RecordService,
        identity: Identity,
        record: dict | Model | FileRecord | Record,
        errors: list[dict[str, Any]] | None = None,
        links_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
        expandable_fields: list[ExpandableField] | None = None,
        expand: bool | dict[str, Any] = False,
        nested_links_item: list[NestedLinks] | None = None,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    def __getitem__(self, key: str) -> dict[str, Any] | str: ...
    @property
    def links(self) -> dict[str, Any]: ...
    @property
    def _obj(self) -> Any: ...
    @property
    def data(self) -> _JSON: ...
    @property
    def errors(self) -> list[_JSON]: ...
    def to_dict(self) -> _JSON: ...
    def has_permissions_to(self, actions: list[str] | set[str]) -> dict[str, bool]: ...

class RecordList(ServiceListResult):
    _identity: Identity
    _results: Generator[Hit, None, None] | QueryPagination | list[Hit] | Response
    _service: RecordService
    _schema: ServiceSchemaWrapper
    _params: dict[str, Any] | None
    _links_tpl: LinksTemplate | None
    _links_item_tpl: LinksTemplate | None
    _nested_links_item: list[NestedLinks] | None
    _fields_resolver: FieldsResolver
    _expand: bool

    def __init__(
        self,
        service: RecordService,
        identity: Identity,
        results: Generator[Hit, None, None] | QueryPagination | list[Hit] | Response,
        params: _JSON | None = None,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: LinksTemplate | None = None,
        nested_links_item: list[NestedLinks] | None = None,
        schema: ServiceSchemaWrapper | None = None,
        expandable_fields: list[ExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Generator[dict[str, Any], None, None]: ...
    @property
    def total(self) -> int: ...
    @property
    def aggregations(self) -> dict[str, dict[str, Any]] | None: ...
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...
    @property
    def pagination(self) -> Pagination: ...
    def to_dict(self) -> _JSON: ...

class RecordBulkItem(ServiceBulkItemResult):
    def __init__(
        self, op_type: str, record: dict[str, Any] | Record, errors: list[dict[str, Any]], exc: Exception | None
    ) -> None: ...
    @property
    def op_type(self) -> str: ...
    @property
    def record(self) -> dict[str, Any] | Record: ...
    @property
    def errors(self) -> list[_JSON]: ...
    @property
    def exc(self) -> Exception | None: ...

class RecordBulkList(ServiceBulkListResult):
    _identity: Identity
    _service: RecordService
    _results: list[RecordBulkItem]

    def __init__(
        self,
        service: RecordService,
        identity: Identity,
        results: list[tuple[str, dict[str, Any] | Record, list[dict[str, Any]], None]],
    ) -> None: ...
    @property
    def results(self) -> Iterator[RecordBulkItem]: ...

class ExpandableField(ABC):
    _service_values: dict[RecordService, dict[str, dict[str, Any] | None]]

    def __init__(self, field_name: str) -> None: ...
    @property
    def field_name(self) -> str: ...
    @abstractmethod
    def get_value_service(
        self, value: str | dict[str, str] | list[dict[str, str]]
    ) -> tuple[str, Service] | list[tuple[str, Service]]: ...
    @abstractmethod
    def ghost_record(self, value: dict[str, str]) -> dict[str, Any]: ...
    @abstractmethod
    def system_record(self) -> dict[str, Any] | list[dict[str, Any]]: ...
    def has(self, service: Service, value: str) -> bool: ...
    def add_service_value(self, service: Service, value: str) -> None: ...
    def add_dereferenced_record(self, service: Service, value: str, resolved_rec: dict[str, Any] | None) -> None: ...
    def get_dereferenced_record(self, service: Service, value: str) -> dict[str, Any]: ...
    @abstractmethod
    def pick(
        self, identity: Identity, resolved_rec: dict[str, Any] | list[dict[str, Any]]
    ) -> dict[str, Any] | list[dict[str, Any]] | None: ...

class FieldsResolver:
    _fields: list[ExpandableField] | None

    def __init__(self, expandable_fields: list[ExpandableField] | None) -> None: ...
    def _collect_values(self, hits: list[dict[str, Any]]) -> dict[RecordService, set[str]]: ...
    def _find_fields(self, service: RecordService, value: str) -> list[ExpandableField]: ...
    def _fetch_referenced(self, grouped_values: dict[RecordService, set[str]], identity: Identity) -> None: ...
    def resolve(self, identity: Identity, hits: list[dict[str, Any]]) -> None: ...
    def expand(self, identity: Identity, hit: dict[str, Any]) -> dict[str, dict[str, Any]]: ...

class MultiFieldsResolver(FieldsResolver):
    def _collect_values(self, hits: list[dict[str, Any]]) -> dict[RecordService, set[str]]: ...
    def expand(self, identity: Identity, hit: dict[str, Any]) -> dict[str, dict[str, Any]]: ...
