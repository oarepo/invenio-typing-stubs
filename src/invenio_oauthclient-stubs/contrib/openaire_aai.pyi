# Written by rpte-stubs. Put changes into stubs.toml, not here. de68353b2aefd231
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp
from invenio_oauthclient.contrib.keycloak import KeycloakSettingsHelper
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper
from invenio_oauthclient.models import RemoteToken

class OpenAIREAuthSettingsHelper(OAuthSettingsHelper):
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
        icon_image: str | None = None,
    ) -> None: ...
    @property
    def user_info_url(self) -> str: ...
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...

_openaire_aai_app: OpenAIREAuthSettingsHelper
BASE_APP: dict[str, Any]
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]
_openaire_aai_sandbox_app: KeycloakSettingsHelper
REMOTE_SANDBOX_APP: dict[str, Any]
REMOTE_SANDBOX_REST_APP: dict[str, Any]
OAUTHCLIENT_OPENAIRE_AAI_JWT_DECODE_PARAMS: dict[str, Any]

def account_info_serializer(
    remote: OAuthRemoteApp, resp: dict[str, Any], user_info: dict[str, Any], **kwargs: Any
) -> dict[str, str | dict[str, dict[str, str | None] | str | None]]: ...
def account_info(
    remote: OAuthRemoteApp, resp: dict[str, Any]
) -> dict[str, str | dict[str, dict[str, str | None] | str | None]]: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, Any]) -> None: ...
