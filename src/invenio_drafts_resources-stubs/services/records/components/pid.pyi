# Written by rpte-stubs. Put changes into stubs.toml, not here. 6ea0a606d9627f7f
from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.records.api import Record as _Record
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent

class PIDComponent(ServiceComponent):
    service: RecordService  # type: ignore

    def publish(self, identity: Identity, draft: Draft | None = None, record: Record | None = None) -> None: ...
    def delete_draft(
        self, identity: Identity, draft: Draft | None = None, record: _Record | None = None, force: bool = False
    ) -> None: ...
