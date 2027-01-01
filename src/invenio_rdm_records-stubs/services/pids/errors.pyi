# Written by rpte-stubs. Put changes into stubs.toml, not here. 17b7e39de6b02259
from invenio_i18n import lazy_gettext as _

from ..errors import RDMRecordsException as RDMRecordsException

class PIDSchemeNotSupportedError(RDMRecordsException):
    def __init__(self, schemes: set[str]) -> None: ...

class ProviderNotSupportedError(RDMRecordsException):
    def __init__(self, provider: str, scheme: str) -> None: ...
