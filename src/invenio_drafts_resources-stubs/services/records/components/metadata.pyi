# Written by rpte-stubs. Put changes into stubs.toml, not here. cfc679972c176ff5
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.components import MetadataComponent as MetadataComponent

type _JSON = dict[str, Any]

class DraftMetadataComponent(MetadataComponent):
    service: RecordService  # type: ignore

    def update_draft(
        self, identity: Identity, data: _JSON | None = None, record: Draft | None = None, **kwargs: Any
    ) -> None: ...
    def publish(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def edit(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def new_version(
        self, identity: Identity, draft: Draft | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
