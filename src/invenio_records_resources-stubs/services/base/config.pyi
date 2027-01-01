# Written by rpte-stubs. Put changes into stubs.toml, not here. f7ffd42eb7c9f3b8
from collections.abc import Iterator
from functools import partial
from typing import Any, Self

from flask.app import Flask
from invenio_base.utils import load_or_import_from_config as load_or_import_from_config
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_resources.services.records.components.files import BaseRecordFilesComponent
from invenio_records_resources.services.records.config import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.records.facets.facets import DateFacet, TermsFacet
from invenio_records_resources.services.records.queryparser.query import QueryParser

from .results import (
    ServiceBulkItemResult as ServiceBulkItemResult,
    ServiceBulkListResult as ServiceBulkListResult,
    ServiceItemResult as ServiceItemResult,
    ServiceListResult as ServiceListResult,
)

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
    def __set__(self, obj: ConfiguratorMixin, value: Any | None) -> None: ...
    def __new__(cls, config_key: str, default: Any = None, import_string: bool = False) -> Any: ...

class OptionsSelector:
    iterate_all_options: bool
    available_options: dict[str, dict[str, Any]]
    selected_options: list[str]

    def __init__(self, available_options: dict[str, dict[str, Any]], selected_options: list[str]) -> None: ...
    def __iter__(self) -> Iterator[tuple[str, dict[str, Any]]]: ...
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
