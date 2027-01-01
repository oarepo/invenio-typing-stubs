# Written by rpte-stubs. Put changes into stubs.toml, not here. f9ba87553908126b
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

class RecordFilesProcessorComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
    def lift_embargo(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None
    ) -> None: ...
