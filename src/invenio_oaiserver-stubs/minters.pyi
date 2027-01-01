# Written by rpte-stubs. Put changes into stubs.toml, not here. 0650a87d3b396d0d
from typing import Any
from uuid import UUID

from invenio_pidstore.models import PersistentIdentifier

def oaiid_minter(record_uuid: UUID, data: dict[str, Any]) -> PersistentIdentifier: ...
