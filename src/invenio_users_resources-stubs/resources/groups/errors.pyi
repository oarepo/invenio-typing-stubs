# Written by rpte-stubs. Put changes into stubs.toml, not here. 9786628286382c35
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _

class GroupsException(Exception): ...

class GroupValidationError(GroupsException):
    message: LazyString
    errors: list[Any] | dict[str, Any]
    description: LazyString

    def __init__(self, errors: list[Any] | dict[str, Any]) -> None: ...
