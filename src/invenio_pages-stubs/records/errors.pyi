# Written by rpte-stubs. Put changes into stubs.toml, not here. 6f9fb15ca13bce3d
from invenio_i18n import gettext as _

class PageNotFoundError(Exception):
    def __init__(self, identifier: int | str) -> None: ...

class PageNotCreatedError(Exception):
    def __init__(self, url: str) -> None: ...
