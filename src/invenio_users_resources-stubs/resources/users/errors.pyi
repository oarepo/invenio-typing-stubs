# Written by rpte-stubs. Put changes into stubs.toml, not here. 0a9a56e159954585
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _

class UsersException(Exception): ...

class UserNotFoundError(UsersException):
    description: LazyString
