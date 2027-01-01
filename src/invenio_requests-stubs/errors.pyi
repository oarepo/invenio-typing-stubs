# Written by rpte-stubs. Put changes into stubs.toml, not here. fabe9f50dc04bf5f
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError

type _Text = str | LazyString

class ActionError(Exception):
    action: str
    reason: _Text

    def __init__(self, action: str, reason: _Text | None) -> None: ...
    def __str__(self) -> str: ...

class NoSuchActionError(ActionError):
    def __init__(self, action: str, reason: _Text | None = None) -> None: ...

class CannotExecuteActionError(ActionError):
    def __init__(self, action: str, reason: _Text | None = None) -> None: ...

class RequestLockedError(PermissionDeniedError):
    _description: LazyString

    def __init__(self, description: LazyString | None = None) -> None: ...
    @property
    def description(self) -> LazyString: ...
    def __str__(self) -> str: ...

class RequestEventPermissionError(PermissionDeniedError):
    _description: LazyString

    def __init__(self, description: LazyString | None = None) -> None: ...
    @property
    def description(self) -> LazyString: ...
    def __str__(self) -> str: ...

class ChildrenNotSupportedError(Exception):
    event_type: str
    message: str | LazyString

    def __init__(self, event_type: str, message: str | None = None) -> None: ...

class NestedChildrenNotAllowedError(Exception):
    message: LazyString

    def __init__(self, message: str | None = None) -> None: ...
