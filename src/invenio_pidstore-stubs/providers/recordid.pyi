# Written by rpte-stubs. Put changes into stubs.toml, not here. dc999ca40ddda90e
from typing import Any
from uuid import UUID

from ..models import PIDStatus
from .base import BaseProvider

class RecordIdProvider(BaseProvider):
    pid_type: str
    pid_provider: str | None
    default_status: PIDStatus

    @classmethod
    def create(
        cls, object_type: str | None = None, object_uuid: UUID | None = None, **kwargs: Any
    ) -> RecordIdProvider: ...
