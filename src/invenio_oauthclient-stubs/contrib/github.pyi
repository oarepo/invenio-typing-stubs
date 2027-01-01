# Written by rpte-stubs. Put changes into stubs.toml, not here. 9bbb66687c591cae
from collections.abc import Generator
from typing import Any

from flask.wrappers import Response
from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp
from github3.users import Email
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper
from invenio_oauthclient.models import RemoteToken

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

def _extract_email(emails: Generator[Email, None, None]) -> str: ...
def account_info_serializer(
    remote: OAuthRemoteApp,
    resp: dict[str, int | str],
    user_info: tuple,
    emails_info: Generator[Email, None, None],
    **kwargs: Any,
) -> dict[str, Any]: ...
def account_info(remote: OAuthRemoteApp, resp: dict[str, int | str]) -> dict[str, Any]: ...
def account_setup(remote: OAuthRemoteApp, token: RemoteToken, resp: dict[str, int | str]) -> None: ...
def authorized(resp: dict[str, str], remote: OAuthRemoteApp) -> Response: ...
def authorized_rest(resp: dict[str, str], remote: OAuthRemoteApp) -> Response: ...
def _disconnect(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | None: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def disconnect_rest_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
