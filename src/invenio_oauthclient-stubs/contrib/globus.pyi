# Written by rpte-stubs. Put changes into stubs.toml, not here. 6e95d245a93ded63
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp, OAuthResponse
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper
from invenio_oauthclient.models import RemoteToken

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
