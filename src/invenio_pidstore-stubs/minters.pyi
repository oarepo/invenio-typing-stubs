# Written by rpte-stubs. Put changes into stubs.toml, not here. d462e336e04df947
from typing import Any
from uuid import UUID

from invenio_pidstore.models import PersistentIdentifier

from .providers.recordid import RecordIdProvider as RecordIdProvider
from .providers.recordid_v2 import RecordIdProviderV2 as RecordIdProviderV2

def recid_minter_v2(record_uuid: UUID, data: dict[str, Any]) -> PersistentIdentifier: ...
def recid_minter(record_uuid: UUID, data: dict | dict[str, Any]) -> PersistentIdentifier: ...
