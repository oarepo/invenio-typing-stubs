# Written by rpte-stubs. Put changes into stubs.toml, not here. dc9a9f16b5449655
from collections.abc import Callable, Generator
from functools import partial
from typing import Any, Self

from _typeshed import Incomplete
from flask.app import Flask
from flask_resources.responses import ResponseHandler
from invenio_records_permissions.policies import BasePermissionPolicy
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.records.components.files import BaseRecordFilesComponent
from invenio_records_resources.services.records.config import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.records.facets.facets import DateFacet, TermsFacet
from invenio_records_resources.services.records.queryparser.query import QueryParser
from marshmallow.schema import Schema

from .results import ServiceBulkItemResult, ServiceBulkListResult, ServiceItemResult, ServiceListResult

class ServiceConfig:
    service_id: str | None
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[ServiceItemResult]
    result_list_cls: type[ServiceListResult]
    result_bulk_item_cls: type[ServiceBulkItemResult]
    result_bulk_list_cls: type[ServiceBulkListResult]

def _make_cls(
    cls: type[SearchOptions | BaseRecordFilesComponent], attrs: dict[str, Any]
) -> type[BaseRecordFilesComponent | SearchOptions]: ...

class ConfiguratorMixin:
    @classmethod
    def build(cls, app: Flask) -> Self: ...

class SearchOptionsMixin:
    @classmethod
    def customize(cls, opts: SearchConfig) -> type[SearchOptions]: ...

class FromConfig:
    config_key: str
    default: Any
    import_string: bool

    def __init__(self, config_key: str, default: Any = None, import_string: bool = False) -> None: ...
    def __get__(self, obj: Any, objtype: type[ConfiguratorMixin] | None = None) -> Any: ...
    def __set_name__(self, owner: type[ConfiguratorMixin], name: str) -> None: ...
    def __set__(
        self,
        obj: ConfiguratorMixin,
        value: bool
        | Callable[..., Incomplete]
        | dict[str | type[Exception], Callable[..., Incomplete] | ResponseHandler | str]
        | int
        | list[Incomplete | type[BaseServiceComponent]]
        | set[str]
        | type[Incomplete | BasePermissionPolicy | Record | Schema]
        | None,
    ) -> None: ...
    def __new__(cls, config_key: str, default: Any = None, import_string: bool = False) -> Any: ...

class OptionsSelector:
    iterate_all_options: bool
    available_options: dict[str, dict[str, Any]]
    selected_options: list[str]

    def __init__(self, available_options: dict[str, dict[str, Any]], selected_options: list[str]) -> None: ...
    def __iter__(self) -> Generator[tuple[str, dict[str, Any]], None, None]: ...
    def map_option(self, key: str, option: dict[str, Any]) -> tuple[str, dict[str, Any]]: ...
    def __call__(self) -> Self: ...

class SortOptionsSelector(OptionsSelector):
    default: str
    default_no_query: str

    def __init__(
        self,
        available_options: dict[str, dict[str, Any]],
        selected_options: list[str],
        default: str | None = None,
        default_no_query: str | None = None,
    ) -> None: ...

class SearchConfig:
    _sort: SortOptionsSelector
    _facets: OptionsSelector
    _query_parser_cls: partial[QueryParser] | None

    def __init__(
        self,
        config: dict[str, Any],
        sort: dict[str, dict[str, Any]] | None = None,
        facets: dict[str, dict[str, Any]] | None = None,
    ) -> None: ...
    @property
    def sort_options(self) -> dict[str, dict[str, Any]]: ...
    @property
    def available_sort_options(self) -> dict[str, dict[str, Any]]: ...
    @property
    def sort_default(self) -> str: ...
    @property
    def sort_default_no_query(self) -> str: ...
    @property
    def facets(self) -> dict[str, DateFacet | TermsFacet]: ...
    @property
    def query_parser_cls(self) -> partial[QueryParser] | None: ...

class FromConfigSearchOptions:
    config_key: str
    sort_key: str
    facet_key: str
    default: dict[str, Any]
    search_option_cls: type[SearchOptions]
    search_option_cls_key: str | None

    def __init__(
        self,
        config_key: str,
        sort_key: str,
        facet_key: str,
        default: dict[str, Any] | None = None,
        search_option_cls: type[SearchOptions] | None = None,
        search_option_cls_key: str | None = None,
    ) -> None: ...
    def __get__(self, obj: Any, objtype: type[RecordServiceConfig] | None = None) -> Any: ...
    def __new__(
        cls,
        config_key: str,
        sort_key: str,
        facet_key: str,
        default: dict[str, Any] | None = None,
        search_option_cls: type[SearchOptions] | None = None,
        search_option_cls_key: str | None = None,
    ) -> Any: ...
