# Written by rpte-stubs. Put changes into stubs.toml, not here. c9d9022759df436b
from datetime import timedelta
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp, OAuthResponse
from flask_principal import (
    AnonymousIdentity as AnonymousIdentity,
    Identity,
    RoleNeed as RoleNeed,
    UserNeed as UserNeed,
    identity_changed as identity_changed,
    identity_loaded as identity_loaded,
)
from invenio_db import db as db
from invenio_i18n import gettext as _, lazy_gettext as lazy_gettext
from invenio_oauthclient.errors import OAuthCERNRejectedAccountError as OAuthCERNRejectedAccountError
from invenio_oauthclient.handlers.rest import response_handler as response_handler
from invenio_oauthclient.handlers.utils import (
    require_more_than_one_external_account as require_more_than_one_external_account,
)
from invenio_oauthclient.models import RemoteAccount as RemoteAccount, RemoteToken
from invenio_oauthclient.oauth import (
    oauth_link_external_id as oauth_link_external_id,
    oauth_unlink_external_id as oauth_unlink_external_id,
)
from invenio_oauthclient.proxies import current_oauthclient as current_oauthclient

OAUTHCLIENT_CERN_OPENID_REFRESH_TIMEDELTA: timedelta
OAUTHCLIENT_CERN_OPENID_SESSION_KEY: str
OAUTHCLIENT_CERN_OPENID_ALLOWED_ROLES: list[str]
BASE_APP: dict[str, Any]
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]
OAUTHCLIENT_CERN_OPENID_USERINFO_URL: str
OAUTHCLIENT_CERN_OPENID_JWT_TOKEN_DECODE_PARAMS: dict[str, Any]
cern_oauth_blueprint: _Blueprint

def find_remote_by_client_id(client_id: str) -> OAuthRemoteApp | None: ...
def fetch_extra_data(resource: dict[str, Any]) -> dict[str, str]: ...
def account_roles_and_extra_data(
    account: RemoteAccount, resource: dict[str, Any], refresh_timedelta: timedelta | None = None
) -> list[str]: ...
def extend_identity(identity: Identity, roles: list[str]) -> None: ...
def disconnect_identity(identity: Identity) -> None: ...
def get_dict_from_response(response: OAuthResponse) -> dict[str, Any]: ...
def get_resource(remote: OAuthRemoteApp, token_response: dict[str, int | str] | None = None) -> dict[str, Any]: ...
def _account_info(remote: OAuthRemoteApp, resp: dict[str, int | str] | None) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, int | str] | None) -> dict[str, Any] | Response: ...
def account_info_rest(remote: OAuthRemoteApp, resp: dict[str, int | str] | None) -> dict[str, Any] | Response: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, int | str]) -> None: ...
@identity_changed.connect
def on_identity_changed(sender: Flask, identity: Identity) -> None: ...
@identity_loaded.connect
def on_identity_loaded(sender: Flask, identity: Identity) -> None: ...
