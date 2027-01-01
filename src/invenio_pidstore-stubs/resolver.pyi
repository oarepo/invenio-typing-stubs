# Written by rpte-stubs. Put changes into stubs.toml, not here. 40478eec905333d3
from collections.abc import Callable
from uuid import UUID

from .models import PersistentIdentifier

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
