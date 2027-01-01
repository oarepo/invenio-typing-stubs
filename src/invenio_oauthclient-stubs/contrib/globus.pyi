# Written by rpte-stubs. Put changes into stubs.toml, not here. b1619129f85d9f79
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp, OAuthResponse
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from invenio_oauthclient import current_oauthclient as current_oauthclient
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper as OAuthSettingsHelper
from invenio_oauthclient.errors import OAuthResponseError as OAuthResponseError
from invenio_oauthclient.handlers.rest import response_handler as response_handler
from invenio_oauthclient.handlers.utils import (
    require_more_than_one_external_account as require_more_than_one_external_account,
)
from invenio_oauthclient.models import RemoteAccount as RemoteAccount, RemoteToken
from invenio_oauthclient.oauth import (
    oauth_link_external_id as oauth_link_external_id,
    oauth_unlink_external_id as oauth_unlink_external_id,
)

class GlobusOAuthSettingsHelper(OAuthSettingsHelper):
    _handlers: dict[str, Any]
    _rest_handlers: dict[str, Any]

    def __init__(
        self,
        title: LazyString | str | None = None,
        description: LazyString | str | None = None,
        base_url: str | None = None,
        app_key: str | None = None,
        precedence_mask: dict[str, bool] | None = None,
        signup_options: dict[str, bool] | None = None,
    ) -> None: ...
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...
    @property
    def user_info_url(self) -> str: ...
    @property
    def user_identity_url(self) -> str: ...

_globus_app: GlobusOAuthSettingsHelper
BASE_APP: dict[str, Any]
GLOBUS_USER_INFO_URL: str
GLOBUS_USER_ID_URL: str
GLOBUS_EXTERNAL_METHOD: str
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]

def get_dict_from_response(response: OAuthResponse) -> dict[str, Any]: ...
def get_user_info(remote: OAuthRemoteApp) -> dict[str, Any]: ...
def get_user_id(remote: OAuthRemoteApp, email: str) -> str: ...
def account_info_serializer(
    remote: OAuthRemoteApp, resp: dict[str, Any], user_info: dict[str, Any], user_id: str, **kwargs: Any
) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, Any]) -> dict[str, Any]: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, Any]) -> None: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
