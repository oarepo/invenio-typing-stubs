# Written by rpte-stubs. Put changes into stubs.toml, not here. 47bf08af706e103e
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.service import RecordService

class VCSComponent(ServiceComponent):
    service: FileService | RecordService

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
