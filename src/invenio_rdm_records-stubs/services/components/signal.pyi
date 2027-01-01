# Written by rpte-stubs. Put changes into stubs.toml, not here. 49edfa01b4380347
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.services import RDMRecordService

class SignalComponent(ServiceComponent):
    service: RDMRecordService  # type: ignore

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
