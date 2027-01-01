# Written by rpte-stubs. Put changes into stubs.toml, not here. 9066e0e16f1ad004
from invenio_i18n import gettext as _

class RequestFileSizeLimitError(Exception):
    def __init__(self) -> None: ...

class RequestFileNotFoundError(Exception):
    def __init__(self) -> None: ...

class RequestFileArgumentMissingError(Exception):
    def __init__(self) -> None: ...
