# Written by rpte-stubs. Put changes into stubs.toml, not here. e3a743bf144575be
from collections.abc import Callable

from flask_principal import Identity
from invenio_records_resources.services.base.service import Service
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.service import RecordService

class ServiceRegistry:
    _services: dict[str, Service]

    def __init__(self) -> None: ...
    def register(self, service_instance: Service, service_id: str | None = None) -> None: ...
    def get(self, service_id: str) -> FileService | RecordService: ...
    def get_service_id(self, instance: FileService) -> str: ...

class NotificationRegistry:
    _handlers: dict[str, list[Callable[[Identity, str, list[tuple[int, str, int]], str], bool]]]

    def __init__(self) -> None: ...
    def register(
        self, record_type: str, handler: Callable[[Identity, str, list[tuple[int, str, int]], str], bool]
    ) -> None: ...
    def get(self, record_type: str) -> list[Callable[[Identity, str, list[tuple[int, str, int]], str], bool]]: ...
