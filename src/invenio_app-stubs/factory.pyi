# Written by rpte-stubs. Put changes into stubs.toml, not here. 438b093afb2478d9
from collections.abc import Callable

from flask.app import Flask
from invenio_base.app import create_app_factory as create_app_factory
from invenio_base.urls import create_invenio_apps_urls_builder_factory as create_invenio_apps_urls_builder_factory
from invenio_base.wsgi import create_wsgi_factory as create_wsgi_factory, wsgi_proxyfix as wsgi_proxyfix
from invenio_cache import BytecodeCache as BytecodeCache
from invenio_config import create_config_loader as create_config_loader

env_prefix: str
invenio_config_loader: Callable[..., None]

def instance_path() -> str: ...
def static_folder() -> str: ...
def static_url_path() -> str: ...
def config_loader(app: Flask, **kwargs_config: bool | str) -> None: ...
def app_class() -> type[Flask]: ...

create_api: Callable[..., Flask]
create_ui: Callable[..., Flask]
create_app: Callable[..., Flask]
