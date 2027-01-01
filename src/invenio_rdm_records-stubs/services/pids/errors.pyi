# Written by rpte-stubs. Put changes into stubs.toml, not here. 27faf6ffff6e2a85
from ..errors import RDMRecordsException

class PIDSchemeNotSupportedError(RDMRecordsException):
    def __init__(self, schemes: set[str]) -> None: ...

class ProviderNotSupportedError(RDMRecordsException):
    def __init__(self, provider: str, scheme: str) -> None: ...
