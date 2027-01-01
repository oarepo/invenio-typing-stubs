# Written by rpte-stubs. Put changes into stubs.toml, not here. 91e7b33e88b20717
from collections.abc import KeysView

from invenio_db.uow import UnitOfWork
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.files.transfer.base import Transfer
from invenio_records_resources.services.files.transfer.providers.fetch import FetchTransfer
from invenio_records_resources.services.files.transfer.providers.local import LocalTransfer
from invenio_records_resources.services.files.transfer.providers.multipart import MultipartTransfer
from invenio_records_resources.services.files.transfer.providers.remote import RemoteTransfer

class TransferRegistry:
    _transfers: dict[str, type[FetchTransfer | LocalTransfer | MultipartTransfer | RemoteTransfer]]

    def __init__(self, default_transfer_type: str) -> None: ...
    @property
    def default_transfer_type(self) -> str: ...
    def register(self, transfer_cls: type[Transfer]) -> None: ...
    def get_transfer_class(self, transfer_type: str) -> type[FetchTransfer | LocalTransfer | MultipartTransfer]: ...
    def get_transfer_types(self) -> KeysView[str]: ...
    def get_transfer(
        self,
        *,
        record: Record,
        file_service: FileService | None,
        key: str | None = None,
        transfer_type: str | None = None,
        file_record: FileRecord | None = None,
        uow: UnitOfWork | None = None,
    ) -> FetchTransfer | LocalTransfer | MultipartTransfer: ...
