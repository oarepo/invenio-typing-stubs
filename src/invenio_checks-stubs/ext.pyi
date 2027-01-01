# Written by rpte-stubs. Put changes into stubs.toml, not here. b974223f038ccb2e
from flask.app import Flask

from .base import ChecksRegistry, CheckTargetsRegistry

class InvenioChecks(object):
    checks_registry: ChecksRegistry
    targets_registry: CheckTargetsRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
