# Written by rpte-stubs. Put changes into stubs.toml, not here. c396234824f687b2
from functools import cached_property

from flask.app import Flask
from invenio_files_rest.app import Flask as _Flask
from invenio_records_resources.services.files.transfer.registry import TransferRegistry

from .registry import NotificationRegistry, ServiceRegistry

class InvenioRecordsResources(object):
    app: _Flask
    registry: ServiceRegistry
    notification_registry: NotificationRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    @cached_property
    def transfer_registry(self) -> TransferRegistry: ...
    def init_config(self, app: Flask) -> None: ...
