# Written by rpte-stubs. Put changes into stubs.toml, not here. 92304338aae1b723
from invenio_i18n import gettext as _

class SecretLinkError(Exception): ...

class InvalidPermissionLevelError(SecretLinkError):
    def __init__(self, permission_level: str) -> None: ...
