# Written by rpte-stubs. Put changes into stubs.toml, not here. f5564b8babec9565
from collections.abc import Callable, Iterator
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from invenio_base.utils import entry_points as entry_points
from opensearchpy.client import OpenSearch
from werkzeug.utils import cached_property

from . import config as config
from .cli import index as index_cmd
from .engine import (
    ES as ES,
    OS as OS,
    SEARCH_DISTRIBUTION as SEARCH_DISTRIBUTION,
    SearchEngine as SearchEngine,
    dsl as dsl,
    search as search,
)
from .errors import (
    IndexAlreadyExistsError as IndexAlreadyExistsError,
    NotAllowedMappingUpdate as NotAllowedMappingUpdate,
)
from .utils import (
    build_alias_name as build_alias_name,
    build_index_from_parts as build_index_from_parts,
    build_index_name as build_index_name,
    timestamp_suffix as timestamp_suffix,
)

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
    def _get_indices(self, tree_or_filename: dict[str, Any]) -> Iterator[str]: ...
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
    ) -> Iterator[tuple[str, dict[str, bool | str]]]: ...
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
    def put_templates(self, ignore: list[int] | None = None) -> Iterator[tuple[str, dict[str, bool]]]: ...
    def put_component_templates(self, ignore: list[int] | None = None) -> Iterator[tuple[str, dict[str, bool]]]: ...
    def put_index_templates(self, ignore: list[int] | None = None) -> Iterator[tuple[str, dict[str, bool]]]: ...
    def delete(
        self, ignore: list[int] | None = None, index_list: list[str] | None = None
    ) -> Iterator[tuple[str, dict[str, bool]]]: ...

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
