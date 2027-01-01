# Written by rpte-stubs. Put changes into stubs.toml, not here. 124137a060ccef35
from collections.abc import Generator
from typing import Any

from flask_babel.speaklater import LazyString

class SearchOptionsSelector:
    available_options: dict[str, dict[str, Any]] | None
    selected_options: list[str]

    def __init__(self, available_options: dict[str, dict[str, Any]] | None, selected_options: list[str]) -> None: ...
    def __iter__(self) -> Generator[dict[str, Any], None, None]: ...
    def map_option(self, key: str, option: dict[str, Any]) -> tuple[str, dict[str, Any]]: ...

class SortConfig(SearchOptionsSelector):
    default: str
    default_no_query: str

    def __init__(
        self,
        available_options: dict[str, dict[str, Any]],
        selected_options: list[str],
        default: str | None = None,
        default_no_query: str | None = None,
    ) -> None: ...
    def map_option(self, key: str, option: dict[str, Any]) -> dict[str, LazyString | str]: ...

class FacetsConfig(SearchOptionsSelector):
    def map_option(self, key: str, option: dict[str, Any]) -> dict[str, Any]: ...

class SearchAppConfig:
    default_options: dict[str, Any]

    def __init__(self, configuration_options: dict[str, Any]) -> None: ...
    @property
    def appId(self) -> str: ...
    @property
    def initialQueryState(self) -> dict[str, Any]: ...
    @property
    def searchApi(self) -> dict[str, dict[str, Any]]: ...
    @property
    def layoutOptions(self) -> dict[str, bool]: ...
    @property
    def sortOptions(self) -> list[dict[str, LazyString | str]]: ...
    @property
    def aggs(self) -> list[dict[str, Any]]: ...
    @property
    def paginationOptions(self) -> dict[str, Any]: ...
    @property
    def defaultSortingOnEmptyQueryString(self) -> dict[str, str]: ...
    @classmethod
    def generate(cls, options: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

def sort_config(config_name: str, sort_options: dict[str, dict[str, Any]]) -> SortConfig: ...
def facets_config(config_name: str, available_facets: dict[str, dict[str, Any]] | None) -> FacetsConfig: ...
def search_app_config(
    config_name: str,
    available_facets: dict[str, dict[str, Any]] | None,
    sort_options: dict[str, dict[str, Any]],
    endpoint: str,
    headers: dict[str, str],
    overrides: dict[str, Any] | None = None,
    **kwargs: Any,
) -> dict[str, Any]: ...
