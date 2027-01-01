# Written by rpte-stubs. Put changes into stubs.toml, not here. c0f48e401ce8b144
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_accounts.models import User
from werkzeug.local import LocalProxy

type _CurrentUser = User | LocalProxy[Any]

def _enforce_user_limit(
    user: _CurrentUser, limit_key: str, key_prefix_key: str, message_key: str
) -> tuple[bool, LazyString | None]: ...
def enforce_forgot_password_limit(user: _CurrentUser) -> tuple[bool, LazyString | None]: ...
def enforce_login_limit(user: _CurrentUser) -> tuple[bool, LazyString | None]: ...
def enforce_send_confirmation_limit(user: _CurrentUser) -> tuple[bool, LazyString | None]: ...
