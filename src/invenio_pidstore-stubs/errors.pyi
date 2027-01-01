# Written by rpte-stubs. Put changes into stubs.toml, not here. 2afb8c6278bd2e17
from typing import Any

from invenio_pidstore.models import PersistentIdentifier

class PersistentIdentifierError(Exception): ...

class PIDValueError(PersistentIdentifierError):
    pid_type: str
    pid_value: str | None

    def __init__(self, pid_type: str, pid_value: str | None, *args: Any, **kwargs: Any) -> None: ...

class PIDDoesNotExistError(PIDValueError): ...
class PIDAlreadyExists(PIDValueError): ...

class ResolverError(PersistentIdentifierError):
    pid: PersistentIdentifier

    def __init__(self, pid: PersistentIdentifier, *args: Any, **kwargs: Any) -> None: ...

class PIDDeletedError(ResolverError):
    record: dict | dict[str, str] | None

    def __init__(
        self, pid: PersistentIdentifier, record: dict | dict[str, str] | None, *args: Any, **kwargs: Any
    ) -> None: ...

class PIDMissingObjectError(ResolverError): ...
class PIDUnregistered(ResolverError): ...

class PIDRedirectedError(ResolverError):
    destination_pid: PersistentIdentifier

    def __init__(
        self, pid: PersistentIdentifier, dest_pid: PersistentIdentifier, *args: Any, **kwargs: Any
    ) -> None: ...

class PIDObjectAlreadyAssigned(PersistentIdentifierError): ...
class PIDInvalidAction(PersistentIdentifierError): ...
