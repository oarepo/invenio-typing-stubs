# Written by rpte-stubs. Put changes into stubs.toml, not here. 28cf116db180ce08
from typing import Any, Self
from uuid import UUID

from ..models import PersistentIdentifier as PersistentIdentifier, PIDStatus as PIDStatus

class BaseProvider:
    pid_type: str | None
    pid_provider: str | None
    default_status: PIDStatus
    pid: PersistentIdentifier

    @classmethod
    def create(
        cls,
        pid_type: str | None = None,
        pid_value: str | None = None,
        object_type: str | None = None,
        object_uuid: str | UUID | None = None,
        status: PIDStatus | None = None,
        **kwargs: Any,
    ) -> Self: ...
    @classmethod
    def get(cls, pid_value: str, pid_type: str | None = None, **kwargs: Any) -> Self: ...
    def __init__(self, pid: PersistentIdentifier, **kwargs: Any) -> None: ...
    def reserve(self) -> bool: ...
    def register(self) -> bool: ...
    def update(self) -> None: ...
    def delete(self) -> bool: ...
    def sync_status(self) -> None: ...
