# Written by rpte-stubs. Put changes into stubs.toml, not here. 01d3b28b6297d9dc
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any

from flask.app import Flask as _Flask
from werkzeug.routing.converters import BaseConverter
from werkzeug.routing.map import Map as _Map

from ..utils import entry_points as iter_entry_points
from .proxies import current_app_map_adapter as current_app_map_adapter, other_app_map_adapter as other_app_map_adapter

class InvenioUrlsBuilder(ABC):
    @abstractmethod
    def build(
        self, endpoint: str, values: dict[str, Any], method: str | None = None, anchor: str | None = None
    ) -> str: ...

class NoOpInvenioUrlsBuilder(InvenioUrlsBuilder):
    def build(
        self, endpoint: str, values: dict[str, Any], method: str | None = None, anchor: str | None = None
    ) -> str: ...

class InvenioAppsUrlsBuilder(InvenioUrlsBuilder):
    cfg_of_app_prefix: str
    cfg_of_other_app_prefix: str
    groups_of_other_app_entrypoints: dict[str, list[str]]
    url_map: _Map

    def __init__(
        self,
        cfg_of_app_prefix: str,
        cfg_of_other_app_prefix: str,
        groups_of_other_app_entrypoints: dict[str, list[str]],
    ) -> None: ...
    def _load_converters(self, app_tmp: _Flask, defaults: dict[str, type[BaseConverter]] | None = None) -> None: ...
    def _load_blueprints(self, app_tmp: _Flask) -> None: ...
    def setup(self, app: _Flask, **kwargs: Any) -> None: ...
    def prefix(self, site_cfg: str) -> str: ...
    def build(
        self, endpoint: str, values: dict[str, Any], method: str | None = None, anchor: str | None = None
    ) -> str: ...

def create_invenio_apps_urls_builder_factory(
    cfg_of_app_prefix: str, cfg_of_other_app_prefix: str, groups_of_other_app_entrypoints: dict[str, list[str]]
) -> Callable[[_Flask], InvenioAppsUrlsBuilder]: ...
