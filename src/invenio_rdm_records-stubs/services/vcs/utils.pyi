# Written by rpte-stubs. Put changes into stubs.toml, not here. e47f5cd6d6365750
from uuid import UUID

from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier

def retrieve_recid_by_uuid(rec_uuid: UUID) -> PersistentIdentifier: ...
