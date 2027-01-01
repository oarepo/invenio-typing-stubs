# Written by rpte-stubs. Put changes into stubs.toml, not here. 71ddb70fba63f9b7
from collections.abc import Callable, Sequence
from types import MethodType
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask as _Flask
from flask.blueprints import Blueprint
from flask.cli import FlaskGroup
from invenio_base.urls.builders import InvenioUrlsBuilder
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.routing.converters import BaseConverter

from .signals import app_created as app_created, app_loaded as app_loaded
from .urls.builders import NoOpInvenioUrlsBuilder as NoOpInvenioUrlsBuilder
from .urls.helpers import invenio_url_for as invenio_url_for
from .utils import entry_points as iter_entry_points

type _BlueprintOrFactory = Blueprint | Callable[[_Flask], Blueprint]

def create_app_factory(
    app_name: str,
    config_loader: Callable[..., None] | None = None,
    extension_entry_points: list[str] | None = None,
    extensions: Sequence[Callable[[_Flask], object]] | None = None,
    blueprint_entry_points: list[str] | None = None,
    blueprints: Sequence[_BlueprintOrFactory] | None = None,
    converter_entry_points: list[str] | None = None,
    converters: dict[str, type[BaseConverter]] | None = None,
    finalize_app_entry_points: list[str] | None = None,
    wsgi_factory: Callable[..., MethodType | DispatcherMiddleware | ProxyFix] | None = None,
    urls_builder_factory: Callable[..., InvenioUrlsBuilder] | None = None,
    **app_kwargs: Callable[[], str] | str | type[_Flask],
) -> Callable[..., _Flask]: ...
def create_cli(create_app: Callable[..., _Flask] | None = None) -> FlaskGroup: ...
def finalize_app_loader(app: _Flask, entry_points: list[str] | None = None) -> None: ...
def app_loader(
    app: _Flask, entry_points: list[str] | None = None, modules: Sequence[Callable[[_Flask], object]] | None = None
) -> None: ...
def blueprint_loader(
    app: _Flask, entry_points: list[str] | None = None, modules: Sequence[_BlueprintOrFactory] | None = None
) -> None: ...
def urls_builder_loader(app: _Flask, factory: Callable[..., InvenioUrlsBuilder], **kwargs: Any) -> None: ...
def converter_loader(
    app: _Flask, entry_points: list[str] | None = None, modules: dict[str, type[BaseConverter]] | None = None
) -> None: ...
def _loader(
    app: _Flask,
    init_func: Callable[[Callable[[_Flask], object] | Blueprint | str | type[Incomplete]], object],
    entry_points: list[str] | None = None,
    modules: list[Callable[[_Flask], object] | Blueprint | str | type[Incomplete]] | None = None,
) -> None: ...
def base_app(
    import_name: str,
    instance_path: str | None = None,
    static_folder: str | None = None,
    static_url_path: str = "/static",
    template_folder: str = "templates",
    instance_relative_config: bool = True,
    root_path: str | None = None,
    app_class: type[_Flask] = ...,
) -> _Flask: ...
def configure_warnings() -> None: ...
