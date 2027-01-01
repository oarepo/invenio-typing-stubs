# Written by rpte-stubs. Put changes into stubs.toml, not here. edbebb315cff6ad6
from invenio_db import db as db
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_rdm_records.records.api import RDMDraft as RDMDraft, RDMParent as RDMParent, RDMRecord as RDMRecord

def execute_upgrade() -> None: ...
