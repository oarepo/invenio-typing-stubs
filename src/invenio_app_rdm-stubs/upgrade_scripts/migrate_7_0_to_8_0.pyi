# Written by rpte-stubs. Put changes into stubs.toml, not here. d33732c2508236d4
import invenio_rdm_records.fixtures as fixtures
from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_rdm_records.fixtures import (
    PrioritizedVocabulariesFixtures as PrioritizedVocabulariesFixtures,
    VocabulariesFixture as VocabulariesFixture,
)
from invenio_vocabularies.proxies import current_service as vocabulary_svc

def execute_upgrade() -> None: ...
