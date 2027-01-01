# Written by rpte-stubs. Put changes into stubs.toml, not here. a0814e8d8360ff4b
from collections.abc import Callable, Generator
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from opensearchpy.client import OpenSearch
from werkzeug.utils import cached_property

class _SearchState(object):
    app: Flask
    mappings: dict[str, str]
    aliases: dict[str, dict[str, Any]]
    _client: OpenSearch | None
    entry_point_group_templates: str
    entry_point_group_component_templates: str
    entry_point_group_index_templates: str
    _current_suffix: str | None

    def __init__(
        self,
        app: Flask,
        entry_point_group_mappings: str | None = None,
        entry_point_group_templates: str | None = None,
        entry_point_group_component_templates: str | None = None,
        entry_point_group_index_templates: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def current_suffix(self) -> str: ...
    def _collect_templates(self, entrypoint_group: str) -> dict[str, str]: ...
    @cached_property
    def templates(self) -> dict[str, str]: ...
    @cached_property
    def component_templates(self) -> dict[str, str]: ...
    @cached_property
    def index_templates(self) -> dict[str, str]: ...
    @staticmethod
    def _get_mappings_module(module: str) -> str: ...
    def register_mappings(self, alias: str, package_name: str) -> None: ...
    def register_templates(self, module: str) -> dict[str, str]: ...
    def load_entry_point_group_mappings(self, entry_point_group_mappings: str) -> None: ...
    def _client_builder(self) -> OpenSearch: ...
    @property
    def client(self) -> OpenSearch: ...
    def flush_and_refresh(self, index: str) -> bool: ...
    @property
    def cluster_version(self) -> list[int]: ...
    @property
    def cluster_distribution(self) -> str: ...
    @property
    def active_aliases(self) -> dict[str, dict[str, Any]]: ...
    def _get_indices(self, tree_or_filename: dict[str, Any]) -> Generator[str, None, None]: ...
    def create_index(
        self,
        index: str,
        mapping_path: str | None = None,
        prefix: str | None = None,
        suffix: str | None = None,
        create_write_alias: bool = True,
        ignore: list[int] | None = None,
        dry_run: bool = False,
    ) -> tuple[tuple[str, dict[str, bool | str] | None], tuple[str, dict[str, bool] | None]]: ...
    def create(
        self, ignore: list[int] | None = None, ignore_existing: bool = False, index_list: list[str] | None = None
    ) -> Generator[tuple[str, dict[str, bool | str]], None, None]: ...
    def update_mapping(self, index: str, check: bool = True) -> None: ...
    def _replace_prefix(self, template_path: str, body: str, enforce_prefix: bool) -> str: ...
    def _put_template(
        self,
        template_name: str,
        template_file: str,
        put_function: Callable[..., dict[str, bool]],
        ignore: list[int] | None,
        enforce_prefix: bool = True,
    ) -> tuple[str, dict[str, bool]]: ...
    def put_templates(self, ignore: list[int] | None = None) -> Generator[tuple[str, dict[str, bool]], None, None]: ...
    def put_component_templates(
        self, ignore: list[int] | None = None
    ) -> Generator[tuple[str, dict[str, bool]], None, None]: ...
    def put_index_templates(
        self, ignore: list[int] | None = None
    ) -> Generator[tuple[str, dict[str, bool]], None, None]: ...
    def delete(
        self, ignore: list[int] | None = None, index_list: list[str] | None = None
    ) -> Generator[tuple[str, dict[str, bool]], None, None]: ...

class InvenioSearch(object):
    _clients: dict[Incomplete, Incomplete]
    _state: _SearchState

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(
        self,
        app: Flask,
        entry_point_group_mappings: str = "invenio_search.mappings",
        entry_point_group_templates: str = "invenio_search.templates",
        entry_point_group_component_templates: str = "invenio_search.component_templates",
        entry_point_group_index_templates: str = "invenio_search.index_templates",
        **kwargs: Any,
    ) -> None: ...
    @staticmethod
    def init_config(app: Flask) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
