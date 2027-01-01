# Written by rpte-stubs. Put changes into stubs.toml, not here. 2b31e24ea4e3443d
from invenio_i18n import gettext as _

class InvalidResource(Exception):
    def __init__(self, resource: str | None, view: str) -> None: ...

class InvalidExtensionName(KeyError):
    def __init__(self, extension_name: str | None) -> None: ...

class InvalidActionsConfiguration(KeyError):
    def __init__(self) -> None: ...

class MissingResourceConfiguration(Exception):
    def __init__(self, name: str) -> None: ...

class MissingExtensionName(Exception):
    def __init__(self, name: str) -> None: ...

class MissingDefaultGetView(Exception):
    def __init__(self, name: str) -> None: ...
