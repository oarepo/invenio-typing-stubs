# Written by rpte-stubs. Put changes into stubs.toml, not here. 432b1837adf40252
from flask.app import Flask

from . import config as config
from .base import ChecksRegistry as ChecksRegistry, CheckTargetsRegistry as CheckTargetsRegistry
from .utils import (
    aggregate_checks_severity as aggregate_checks_severity,
    get_visible_checks as get_visible_checks,
    translate_field as translate_field,
)

class InvenioChecks(object):
    checks_registry: ChecksRegistry
    targets_registry: CheckTargetsRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
