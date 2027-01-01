# Written by rpte-stubs. Put changes into stubs.toml, not here. 634d9ad56ce00e96
from collections.abc import Callable

from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_rdm_records.proxies import current_rdm_records_service as records_service
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_search import current_search_client as search_client
from invenio_search.engine import dsl as dsl
from invenio_search.utils import prefix_index as prefix_index
from invenio_vocabularies.contrib.affiliations.api import Affiliation as Affiliation
from invenio_vocabularies.contrib.names.api import Name as Name
from opensearch_dsl.query import Query

def run_upgrade(has: Query, migrate: Callable[[RDMRecord | RDMDraft], None]) -> None: ...
def run_upgrade_for_thesis() -> None: ...
def run_upgrade_for_affiliations() -> None: ...
def run_upgrade_for_names() -> None: ...
def run_upgrade_for_event_stats_mappings() -> None: ...
def execute_upgrade() -> None: ...
