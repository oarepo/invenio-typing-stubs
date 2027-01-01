# Written by rpte-stubs. Put changes into stubs.toml, not here. 292a098c2016e1a3
from datetime import datetime
from functools import partial
from typing import Any

from flask.app import Flask
from flask_oauthlib.client import OAuthRemoteApp
from invenio_accounts.models import User
from invenio_db import db as db
from invenio_i18n import gettext as _
from werkzeug.local import LocalProxy

from ..errors import (
    OAuthClientError as OAuthClientError,
    OAuthRejectedRequestError as OAuthRejectedRequestError,
    OAuthResponseError as OAuthResponseError,
)
from ..models import RemoteToken as RemoteToken
from ..proxies import current_oauthclient as current_oauthclient

type _CurrentUser = User | LocalProxy[Any]

def get_session_next_url(remote_app: str) -> str | None: ...
def set_session_next_url(remote_app: str, url: str | None) -> None: ...
def token_session_key(remote_app: str) -> str: ...
def response_token_setter(remote: OAuthRemoteApp, resp: dict[str, Any] | None) -> RemoteToken | None: ...
def oauth1_token_setter(
    remote: OAuthRemoteApp, resp: dict[str, int | str], token_type: str = "", extra_data: dict[str, Any] | None = None
) -> RemoteToken | None: ...
def oauth2_token_setter(
    remote: OAuthRemoteApp, resp: dict[str, Any], token_type: str = "", extra_data: dict[str, Any] | None = None
) -> RemoteToken | None: ...
def make_expiration_time(expires_in: int | None) -> datetime | None: ...
def token_setter(
    remote: OAuthRemoteApp,
    token: RemoteToken | str,
    secret: str = "",
    token_type: str = "",
    extra_data: dict[str, Any] | None = None,
    user: _CurrentUser | None = None,
    refresh_token: str | None = None,
    expires: datetime | None = None,
) -> RemoteToken | None: ...
def token_getter(remote: OAuthRemoteApp, token: str = "") -> tuple[str, str, str | None, datetime | None] | None: ...
def token_delete(
    remote: OAuthRemoteApp, token: str = ""
) -> tuple[RemoteToken | str, str, str | None, str | None] | tuple[str, str] | None: ...
def oauth_logout_handler(sender_app: Flask, user: User | None = None) -> None: ...
def make_token_getter(remote: OAuthRemoteApp) -> partial[tuple[str, str, str | None, datetime | None] | None]: ...
