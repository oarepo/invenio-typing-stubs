# Written by rpte-stubs. Put changes into stubs.toml, not here. 655abcf0e7d28e1a
from typing import Any
from uuid import UUID

from invenio_pidstore.models import PIDStatus as PIDStatus
from invenio_pidstore.providers.base import BaseProvider as BaseProvider

class OAIIDProvider(BaseProvider):
    pid_type: str
    pid_provider: str
    default_status: PIDStatus

    @classmethod
    def create(
        cls, object_type: str | None = None, object_uuid: UUID | None = None, **kwargs: Any
    ) -> OAIIDProvider: ...
