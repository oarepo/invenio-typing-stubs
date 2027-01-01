# Written by rpte-stubs. Put changes into stubs.toml, not here. f2d122cfc2a859fb
from flask_principal import Identity
from invenio_rdm_records.records.api import RDMDraft

class NewRecordVersionReviewPolicy:
    @classmethod
    def requires_review(cls, identity: Identity, draft: RDMDraft) -> bool: ...
