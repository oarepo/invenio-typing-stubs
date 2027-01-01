# Written by rpte-stubs. Put changes into stubs.toml, not here. 9926aeb018379f7d
from re import Pattern

from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _

username_regex: Pattern[str]
USERNAME_RULES: LazyString

def validate_username(username: str) -> None: ...
