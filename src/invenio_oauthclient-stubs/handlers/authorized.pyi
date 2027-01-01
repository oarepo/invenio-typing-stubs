# Written by rpte-stubs. Put changes into stubs.toml, not here. c2c08bcc10beaed7
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from flask_security.forms import ConfirmRegisterForm
from invenio_accounts.models import User
from invenio_oauthclient.models import RemoteToken

def authorized_handler(
    resp: dict[str, Any] | None, remote: OAuthRemoteApp, *args: Any, **kwargs: Any
) -> str | None: ...
def _register_user(
    resp: dict[str, Any], remote: OAuthRemoteApp, account_info: dict[str, Any], form: ConfirmRegisterForm
) -> User: ...
def _complete_authorize(
    resp: dict[str, Any],
    remote: OAuthRemoteApp,
    handlers: dict[str, Callable[..., dict[str, Any] | list[dict[str, str]] | str | Response | None]],
    token: RemoteToken,
) -> None: ...
def extra_signup_handler(
    remote: OAuthRemoteApp, form: ConfirmRegisterForm, *args: Any, **kwargs: Any
) -> str | None: ...
