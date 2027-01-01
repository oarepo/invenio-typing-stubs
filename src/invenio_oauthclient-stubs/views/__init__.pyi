# Written by rpte-stubs. Put changes into stubs.toml, not here. 806b7b4612d69846
from flask.blueprints import Blueprint

from .client import blueprint as client_blueprint
from .settings import blueprint as settings_blueprint

blueprints: list[Blueprint]
