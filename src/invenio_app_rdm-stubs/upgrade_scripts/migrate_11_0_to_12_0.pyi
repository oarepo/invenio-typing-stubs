# Written by rpte-stubs. Put changes into stubs.toml, not here. 2a48e773478799eb
from invenio_access.permissions import system_identity as system_identity
from invenio_communities.communities.records.api import Community as Community
from invenio_communities.communities.records.systemfields.access import ReviewPolicyEnum as ReviewPolicyEnum
from invenio_db import db as db
from invenio_rdm_records.fixtures import PrioritizedVocabulariesFixtures as PrioritizedVocabulariesFixtures
from invenio_rdm_records.proxies import current_rdm_records as current_rdm_records
from invenio_rdm_records.records.api import RDMDraft as RDMDraft, RDMRecord as RDMRecord

def execute_upgrade() -> None: ...
