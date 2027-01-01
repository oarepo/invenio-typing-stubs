# Written by rpte-stubs. Put changes into stubs.toml, not here. 57386d89ab455038
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from flask_security.forms import ConfirmRegisterForm
from invenio_accounts.models import User
from invenio_db import db as db
from invenio_oauthclient.models import RemoteToken

from ..errors import (
    OAuthClientAlreadyAuthorized as OAuthClientAlreadyAuthorized,
    OAuthClientLinkOnlySignup as OAuthClientLinkOnlySignup,
    OAuthClientMustRedirectSignup as OAuthClientMustRedirectSignup,
    OAuthClientTokenNotFound as OAuthClientTokenNotFound,
    OAuthClientTokenNotSet as OAuthClientTokenNotSet,
    OAuthClientUnAuthorized as OAuthClientUnAuthorized,
    OAuthClientUserNotRegistered as OAuthClientUserNotRegistered,
    OAuthClientUserRequiresConfirmation as OAuthClientUserRequiresConfirmation,
)
from ..oauth import (
    oauth_authenticate as oauth_authenticate,
    oauth_get_user as oauth_get_user,
    oauth_register as oauth_register,
)
from ..proxies import current_oauthclient as current_oauthclient
from ..signals import (
    account_info_received as account_info_received,
    account_setup_committed as account_setup_committed,
    account_setup_received as account_setup_received,
)
from ..tasks import create_or_update_roles_task as create_or_update_roles_task
from ..utils import (
    create_csrf_disabled_registrationform as create_csrf_disabled_registrationform,
    fill_form as fill_form,
)
from .token import (
    get_session_next_url as get_session_next_url,
    response_token_setter as response_token_setter,
    token_getter as token_getter,
    token_session_key as token_session_key,
    token_setter as token_setter,
)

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
