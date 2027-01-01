# Written by rpte-stubs. Put changes into stubs.toml, not here. 0b0b787c84ceb216
from re import Pattern

from flask_babel.speaklater import LazyString

username_regex: Pattern[str]
USERNAME_RULES: LazyString

def validate_username(username: str) -> None: ...
