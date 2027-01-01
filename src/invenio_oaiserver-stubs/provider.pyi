# Written by rpte-stubs. Put changes into stubs.toml, not here. 77215619d825717f
from typing import Any
from uuid import UUID

from invenio_pidstore.models import PIDStatus
from invenio_pidstore.providers.base import BaseProvider

class OAIIDProvider(BaseProvider):
    pid_type: str
    pid_provider: str
    default_status: PIDStatus

    @classmethod
    def create(
        cls, object_type: str | None = None, object_uuid: UUID | None = None, **kwargs: Any
    ) -> OAIIDProvider: ...
