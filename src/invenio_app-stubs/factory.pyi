# Written by rpte-stubs. Put changes into stubs.toml, not here. 018849bc981aeae0
from collections.abc import Callable

from flask.app import Flask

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
