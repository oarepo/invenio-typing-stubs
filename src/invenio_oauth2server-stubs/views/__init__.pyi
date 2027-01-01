# Written by rpte-stubs. Put changes into stubs.toml, not here. 8bc78a215ffc77ec
from .server import blueprint as server_blueprint
from .settings import blueprint as settings_blueprint

__all__ = ("server_blueprint", "settings_blueprint")
