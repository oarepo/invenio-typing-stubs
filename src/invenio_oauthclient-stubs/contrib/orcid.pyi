# Written by rpte-stubs. Put changes into stubs.toml, not here. 90d44e928cca2d5b
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper
from invenio_oauthclient.models import RemoteToken

class ORCIDOAuthSettingsHelper(OAuthSettingsHelper):
    _handlers: dict[str, Any]
    _rest_handlers: dict[str, Any]

    def __init__(
        self,
        title: LazyString | str | None = None,
        description: LazyString | str | None = None,
        base_url: str | None = None,
        app_key: str | None = None,
        access_token_url: str | None = None,
        authorize_url: str | None = None,
        precedence_mask: dict[str, bool] | None = None,
        signup_options: dict[str, bool] | None = None,
        icon_image: str | None = None,
    ) -> None: ...
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...

_orcid_app: ORCIDOAuthSettingsHelper
BASE_APP: dict[str, Any]
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]
_orcid_member_app: ORCIDOAuthSettingsHelper
REMOTE_MEMBER_APP: dict[str, Any]
_orcid_sandbox_app: ORCIDOAuthSettingsHelper
REMOTE_SANDBOX_APP: dict[str, Any]
REMOTE_SANDBOX_REST_APP: dict[str, Any]
_orcid_sandbox_member_app: ORCIDOAuthSettingsHelper
REMOTE_SANDBOX_MEMBER_APP: dict[str, Any]

def account_info_serializer(remote: OAuthRemoteApp, resp: dict[str, int | str], **kwargs: Any) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, int | str]) -> dict[str, Any]: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, int | str]) -> None: ...
