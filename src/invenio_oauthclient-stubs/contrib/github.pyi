# Written by rpte-stubs. Put changes into stubs.toml, not here. 9114412371eb7b5d
from collections.abc import Iterator
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp
from github3.users import Email
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from invenio_oauthclient import current_oauthclient as current_oauthclient
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper as OAuthSettingsHelper
from invenio_oauthclient.errors import OAuthResponseError as OAuthResponseError
from invenio_oauthclient.handlers import (
    authorized_signup_handler as authorized_signup_handler,
    oauth_error_handler as oauth_error_handler,
)
from invenio_oauthclient.handlers.rest import (
    authorized_signup_handler as authorized_signup_rest_handler,
    oauth_resp_remote_error_handler as oauth_resp_remote_error_handler,
    response_handler as response_handler,
)
from invenio_oauthclient.handlers.utils import (
    require_more_than_one_external_account as require_more_than_one_external_account,
)
from invenio_oauthclient.models import RemoteAccount as RemoteAccount, RemoteToken
from invenio_oauthclient.oauth import (
    oauth_link_external_id as oauth_link_external_id,
    oauth_unlink_external_id as oauth_unlink_external_id,
)

class GitHubOAuthSettingsHelper(OAuthSettingsHelper):
    _handlers: dict[str, Any]
    _rest_handlers: dict[str, Any]

    def __init__(
        self,
        title: LazyString | str | None = None,
        description: LazyString | str | None = None,
        base_url: str | None = None,
        app_key: str | None = None,
        icon: str | None = None,
        precedence_mask: dict[str, bool] | None = None,
        signup_options: dict[str, bool] | None = None,
    ) -> None: ...
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...

_github_app: GitHubOAuthSettingsHelper
BASE_APP: dict[str, Any]
REMOTE_APP: dict[str, Any]
REMOTE_REST_APP: dict[str, Any]

def _extract_email(emails: Iterator[Email]) -> str: ...
def account_info_serializer(
    remote: OAuthRemoteApp, resp: dict[str, int | str], user_info: tuple, emails_info: Iterator[Email], **kwargs: Any
) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, int | str]) -> dict[str, Any]: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, int | str]) -> None: ...
def authorized(resp: dict[str, str], remote: OAuthRemoteApp) -> Response: ...
def authorized_rest(resp: dict[str, str], remote: OAuthRemoteApp) -> Response: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
