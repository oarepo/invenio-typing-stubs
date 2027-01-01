# Written by rpte-stubs. Put changes into stubs.toml, not here. ac3db9fc09d5f6ee
from typing import Any
from uuid import UUID

from invenio_pidstore.models import PersistentIdentifier

def recid_minter_v2(record_uuid: UUID, data: dict[str, Any]) -> PersistentIdentifier: ...
def recid_minter(record_uuid: UUID, data: dict | dict[str, Any]) -> PersistentIdentifier: ...
