# Written by rpte-stubs. Put changes into stubs.toml, not here. d345686a9bf6e24b
from typing import Any
from uuid import UUID

from ..models import PIDStatus as PIDStatus, RecordIdentifier as RecordIdentifier
from .base import BaseProvider as BaseProvider

class RecordIdProvider(BaseProvider):
    pid_type: str
    pid_provider: str | None
    default_status: PIDStatus

    @classmethod
    def create(
        cls, object_type: str | None = None, object_uuid: str | UUID | None = None, **kwargs: Any
    ) -> RecordIdProvider: ...
