# Written by rpte-stubs. Put changes into stubs.toml, not here. 91114f9684b68568
from invenio_checks.base import CheckTarget
from invenio_checks.models import CheckRun
from invenio_rdm_records.records.api import RDMDraft, RDMRecord

class RecordCheckTarget(CheckTarget):
    id: str

    def resolve(self, check_run: CheckRun) -> RDMDraft | RDMRecord: ...
