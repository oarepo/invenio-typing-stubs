# Written by rpte-stubs. Put changes into stubs.toml, not here. 3133a5c1c2cc3e32
from invenio_checks.base import CheckTarget as CheckTarget
from invenio_checks.models import CheckRun
from invenio_rdm_records.proxies import current_rdm_records_service as service
from invenio_rdm_records.records.api import RDMDraft, RDMRecord

class RecordCheckTarget(CheckTarget):
    id: str

    def resolve(self, check_run: CheckRun) -> RDMDraft | RDMRecord: ...
