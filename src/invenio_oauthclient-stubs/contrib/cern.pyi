# Written by rpte-stubs. Put changes into stubs.toml, not here. 8eec66aec2da9afb
from datetime import timedelta
from re import Pattern
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_babel import LazyString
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

OAUTHCLIENT_CERN_HIDDEN_GROUPS: tuple[
    str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str, str
]
OAUTHCLIENT_CERN_HIDDEN_GROUPS_RE: tuple[Pattern[str], Pattern[str], Pattern[str]]
OAUTHCLIENT_CERN_REFRESH_TIMEDELTA: timedelta
OAUTHCLIENT_CERN_SESSION_KEY: str
OAUTHCLIENT_CERN_ALLOWED_IDENTITY_CLASSES: list[str]
BASE_APP: dict[str, LazyString | str | dict[str, str | None | dict[str, str]]]
REMOTE_APP: dict[str, LazyString | str | dict[str, str] | dict[str, str | None | dict[str, str]]]
REMOTE_REST_APP: dict[str, LazyString | str | dict[str, str] | dict[str, str | None | dict[str, str]]]
REMOTE_SANDBOX_APP: dict[str, LazyString | str | dict[str, str] | dict[str, str | None | dict[str, str]]]
REMOTE_APP_RESOURCE_API_URL: str
REMOTE_APP_RESOURCE_SCHEMA: str
cern_oauth_blueprint: _Blueprint

@cern_oauth_blueprint.route("/cern/logout")
def logout() -> Response: ...
def find_remote_by_client_id(client_id: str) -> OAuthRemoteApp | None: ...
def fetch_groups(groups: list[str]) -> list[str]: ...
def fetch_extra_data(resource: dict[str, list[str]]) -> dict[str, str | None]: ...
def account_groups_and_extra_data(
    account: RemoteAccount, resource: dict[str, list[str]], refresh_timedelta: timedelta | None = None
) -> list[str]: ...
def extend_identity(identity: Identity, groups: list[str]) -> None: ...
def disconnect_identity(identity: Identity) -> None: ...
def get_dict_from_response(response: OAuthResponse) -> dict[str, list[str]]: ...
def get_resource(remote: OAuthRemoteApp) -> dict[str, list[str]]: ...
def _account_info(
    remote: OAuthRemoteApp, resp: dict[str, int | str] | None
) -> dict[str, str | None | bool | dict[str, str | dict[str, str]]]: ...
def account_info(
    remote: OAuthRemoteApp, resp: dict[str, int | str] | None
) -> dict[str, str | None | bool | dict[str, str | dict[str, str]]] | Response: ...
def account_info_rest(
    remote: OAuthRemoteApp, resp: dict[str, int | str] | None
) -> dict[str, str | None | bool | dict[str, str | dict[str, str]]] | Response | str: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, Any]) -> None: ...
@identity_changed.connect
def on_identity_changed(sender: Flask, identity: Identity) -> None: ...
@identity_loaded.connect
def on_identity_loaded(sender: Flask, identity: Identity) -> None: ...
