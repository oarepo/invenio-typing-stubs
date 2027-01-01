# Written by rpte-stubs. Put changes into stubs.toml, not here. 7db7db130133448c
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.base.service import Service
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.service import RecordService

class BaseServiceComponent:
    service: FileService | RecordService
    _uow: UnitOfWork | None

    def __init__(self, service: Service) -> None: ...
    @property
    def uow(self) -> UnitOfWork: ...
    @uow.setter
    def uow(self, value: UnitOfWork | None) -> None: ...
