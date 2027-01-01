# Written by rpte-stubs. Put changes into stubs.toml, not here. 1452b35d72d6fa9f
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records_resources.services.records.service import RecordService

class VCSComponent(ServiceComponent):
    service: RecordService

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
