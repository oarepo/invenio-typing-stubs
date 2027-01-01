# Written by rpte-stubs. Put changes into stubs.toml, not here. d9ac09031cbad301
from flask_babel.speaklater import LazyString

class GroupsException(Exception): ...

class GroupValidationError(GroupsException):
    message: LazyString
    errors: dict[str, list[str]]
    description: LazyString

    def __init__(self, errors: dict[str, list[str]]) -> None: ...
