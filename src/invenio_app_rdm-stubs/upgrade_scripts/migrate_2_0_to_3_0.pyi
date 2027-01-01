# Written by rpte-stubs. Put changes into stubs.toml, not here. 6534e9e0c55322ec
from invenio_db import db as db
from invenio_rdm_records.records.api import RDMDraft as RDMDraft, RDMParent as RDMParent, RDMRecord as RDMRecord
from invenio_rdm_records.records.models import (
    RDMDraftMetadata as RDMDraftMetadata,
    RDMFileDraftMetadata as RDMFileDraftMetadata,
    RDMRecordMetadata as RDMRecordMetadata,
)

def execute_upgrade() -> None: ...
