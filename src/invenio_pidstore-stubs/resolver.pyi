# Written by rpte-stubs. Put changes into stubs.toml, not here. 616603fa50d5ebf5
from collections.abc import Callable
from uuid import UUID

from .errors import (
    PIDDeletedError as PIDDeletedError,
    PIDMissingObjectError as PIDMissingObjectError,
    PIDRedirectedError as PIDRedirectedError,
    PIDUnregistered as PIDUnregistered,
)
from .models import PersistentIdentifier as PersistentIdentifier

class Resolver:
    pid_type: str
    object_type: str
    object_getter: Callable[[UUID], dict]
    registered_only: bool

    def __init__(
        self,
        pid_type: str | None = None,
        object_type: str | None = None,
        getter: Callable[[UUID], dict] | None = None,
        registered_only: bool = True,
    ) -> None: ...
    def resolve(self, pid_value: str) -> tuple[PersistentIdentifier, dict]: ...
