# Written by rpte-stubs. Put changes into stubs.toml, not here. a23e9ca034b18f6c
from uuid import UUID

from invenio_pidstore.models import PersistentIdentifier

def retrieve_recid_by_uuid(rec_uuid: UUID) -> PersistentIdentifier: ...
