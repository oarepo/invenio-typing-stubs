# Written by rpte-stubs. Put changes into stubs.toml, not here. 64553267db857728
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.service import RecordService as _RecordService
from invenio_i18n import gettext as _
from invenio_records_resources.proxies import current_transfer_registry as current_transfer_registry
from invenio_records_resources.records.api import FileRecord, Record as _Record
from invenio_records_resources.records.systemfields.files.manager import FilesManager
from invenio_records_resources.services.files.transfer.base import TransferStatus as TransferStatus
from invenio_records_resources.services.records.components import (
    BaseRecordFilesComponent as _BaseRecordFilesComponent,
    ServiceComponent as BaseServiceComponent,
)
from invenio_records_resources.services.records.service import RecordService

type _JSON = dict[str, Any]

class ServiceComponent(BaseServiceComponent):
    service: RecordService

    def read_draft(
        self, identity: Identity, draft: Draft | None = None, errors: list[dict[str, Any]] | None = None
    ) -> None: ...
    def update_draft(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Draft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def delete_draft(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, force: bool = False
    ) -> None: ...
    def edit(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def new_version(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def publish(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def import_files(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def post_publish(self, identity: Identity, record: Record | None = None, is_published: bool = False) -> None: ...

class BaseRecordFilesComponent(ServiceComponent, _BaseRecordFilesComponent):
    service: _RecordService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Draft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def update_draft(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Draft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def edit(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def new_version(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def _purge_bucket_and_ovs(self, files: FilesManager) -> None: ...
    def _publish_new(self, identity: Identity, draft: Draft, record: Record) -> None: ...
    def _publish_edit(self, identity: Identity, draft: Draft, record: Record) -> None: ...
    def _check_file_completed(self, file_record: FileRecord) -> bool: ...
    def publish(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def delete_draft(
        self, identity: Identity, draft: Draft | None = None, record: _Record | None = None, force: bool = False
    ) -> None: ...
    def import_files(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
