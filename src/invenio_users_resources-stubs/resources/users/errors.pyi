# Written by rpte-stubs. Put changes into stubs.toml, not here. d9e184accadd99ed
from flask_babel.speaklater import LazyString

class UsersException(Exception): ...

class UserNotFoundError(UsersException):
    description: LazyString
