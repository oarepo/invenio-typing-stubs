# Written by rpte-stubs. Put changes into stubs.toml, not here. a3a8eef42823d878
from invenio_db import db as db
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_rdm_records.records.api import RDMDraft as RDMDraft, RDMRecord as RDMRecord
from invenio_records.systemfields.relations.errors import InvalidCheckValue as InvalidCheckValue

def execute_upgrade() -> None: ...
