# Written by rpte-stubs. Put changes into stubs.toml, not here. ef83cba83bb5d0d4
from collections.abc import Mapping
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from invenio_oauthclient import current_oauthclient as current_oauthclient
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper as OAuthSettingsHelper
from invenio_oauthclient.handlers.rest import response_handler as response_handler
from invenio_oauthclient.handlers.utils import (
    require_more_than_one_external_account as require_more_than_one_external_account,
)
from invenio_oauthclient.models import RemoteAccount as RemoteAccount, RemoteToken
from invenio_oauthclient.oauth import (
    oauth_link_external_id as oauth_link_external_id,
    oauth_unlink_external_id as oauth_unlink_external_id,
)

OAUTHCLIENT_EOSC_AAI_JWT_DECODE_PARAMS: dict[str, Any]

class EOSCAAIOAuthRemoteApp(OAuthRemoteApp):
    access_token_params: dict[str, str]

    def authorize(self, callback: str | None = None, **kwargs: Any) -> Response: ...
    def handle_oauth2_response(self, args: Mapping[str, str]) -> dict[str, Any]: ...

class EOSCAAIOAuthSettingsHelper(OAuthSettingsHelper):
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
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...

_eosc_aai_app: EOSCAAIOAuthSettingsHelper
BASE_APP: dict[str, Any]
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]
_eosc_aai_testing_app: EOSCAAIOAuthSettingsHelper
REMOTE_TESTING_APP: dict[str, Any]
REMOTE_TESTING_REST_APP: dict[str, Any]
_eosc_aai_staging_app: EOSCAAIOAuthSettingsHelper
REMOTE_STAGING_APP: dict[str, Any]
REMOTE_STAGING_REST_APP: dict[str, Any]

def account_info_serializer(remote: OAuthRemoteApp, resp: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, Any]) -> dict[str, Any]: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, Any]) -> None: ...
