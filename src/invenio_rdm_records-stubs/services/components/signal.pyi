# Written by rpte-stubs. Put changes into stubs.toml, not here. 3f4fdb25587ac57a
from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.services import RDMRecordService
from invenio_rdm_records.services.tasks import send_post_published_signal as send_post_published_signal
from invenio_records_resources.services.uow import TaskOp as TaskOp

class SignalComponent(ServiceComponent):
    service: RDMRecordService  # type: ignore

    def publish(self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None) -> None: ...
