# Written by rpte-stubs. Put changes into stubs.toml, not here. 9f05d2dec1d5c896
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.service import RecordService

from .base import BaseRecordFilesComponent

type _JSON = dict[str, Any]

class _DraftMediaFilesComponent(BaseRecordFilesComponent):
    service: RecordService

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
    def _publish_new(self, identity: Identity, draft: Draft, record: Record) -> None: ...
    def edit(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def _publish_edit(self, identity: Identity, draft: Draft, record: Record) -> None: ...
    def new_version(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def import_files(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...

MediaFilesAttrConfig: dict[str, str]

class DraftMediaFilesComponent(_DraftMediaFilesComponent):
    service: RecordService
