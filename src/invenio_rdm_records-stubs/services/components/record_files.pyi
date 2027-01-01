# Written by rpte-stubs. Put changes into stubs.toml, not here. fb7a381e76e6ed23
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

class RecordFilesProcessorComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
    def lift_embargo(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None
    ) -> None: ...
