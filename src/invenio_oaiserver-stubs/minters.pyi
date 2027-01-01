# Written by rpte-stubs. Put changes into stubs.toml, not here. 1c66844620d9f67b
from typing import Any
from uuid import UUID

from invenio_pidstore import current_pidstore as current_pidstore
from invenio_pidstore.models import PersistentIdentifier

from .provider import OAIIDProvider as OAIIDProvider

def oaiid_minter(record_uuid: UUID, data: dict[str, Any]) -> PersistentIdentifier: ...
