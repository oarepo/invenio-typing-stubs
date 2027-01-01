# Written by rpte-stubs. Put changes into stubs.toml, not here. e680dace15b333a1
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from invenio_db import db as db
from invenio_oauthclient import current_oauthclient as current_oauthclient
from invenio_oauthclient.handlers.rest import response_handler as response_handler
from invenio_oauthclient.handlers.utils import (
    require_more_than_one_external_account as require_more_than_one_external_account,
)
from invenio_oauthclient.models import RemoteAccount as RemoteAccount, RemoteToken
from invenio_oauthclient.oauth import (
    oauth_link_external_id as oauth_link_external_id,
    oauth_unlink_external_id as oauth_unlink_external_id,
)

from .helpers import get_user_info as get_user_info

def info_serializer_handler(
    remote: OAuthRemoteApp,
    resp: dict[str, int | str],
    token_user_info: dict[str, bool | int | str],
    user_info: dict[str, bool | str] | None = None,
    **kwargs: Any,
) -> dict[str, Any]: ...
def info_handler(remote: OAuthRemoteApp, resp: dict[str, int | str]) -> dict[str, Any]: ...
def setup_handler(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, int | str]) -> None: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
