# Written by rpte-stubs. Put changes into stubs.toml, not here. e1c9e8ccd0f40138
from typing import Any

from flask.app import Flask
from flask_kvsession import KVSession
from invenio_accounts.models import User
from invenio_db import db as db
from invenio_rest.csrf import reset_token as reset_token
from simplekv.memory.redisstore import RedisStore
from werkzeug.local import LocalProxy

from .geolocation import ip2country as ip2country
from .models import SessionActivity as SessionActivity
from .proxies import current_accounts as current_accounts

type _CurrentUser = User | LocalProxy[Any]

_sessionstore: LocalProxy

def _extract_info_from_useragent(user_agent: str) -> dict[str, str | None]: ...
def add_session(session: KVSession | None = None) -> None: ...
def login_listener(app: Flask, user: User) -> None: ...
def logout_listener(app: Flask, user: User) -> None: ...
def csrf_token_reset(app: Flask, user: User) -> None: ...
def delete_session(sid_s: str) -> int: ...
def delete_user_sessions(user: _CurrentUser) -> bool: ...
def default_session_store_factory(app: Flask) -> RedisStore: ...
