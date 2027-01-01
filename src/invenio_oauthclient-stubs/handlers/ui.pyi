# Written by rpte-stubs. Put changes into stubs.toml, not here. a4c295170980f6c1
from collections.abc import Callable
from functools import partial
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from flask_security.forms import ConfirmRegisterForm
from invenio_db import db as db
from invenio_i18n import gettext as _

from ..errors import (
    AlreadyLinkedError as AlreadyLinkedError,
    OAuthClientAlreadyAuthorized as OAuthClientAlreadyAuthorized,
    OAuthClientError as OAuthClientError,
    OAuthClientLinkOnlySignup as OAuthClientLinkOnlySignup,
    OAuthClientMustRedirectLogin as OAuthClientMustRedirectLogin,
    OAuthClientMustRedirectSignup as OAuthClientMustRedirectSignup,
    OAuthClientTokenNotFound as OAuthClientTokenNotFound,
    OAuthClientTokenNotSet as OAuthClientTokenNotSet,
    OAuthClientUnAuthorized as OAuthClientUnAuthorized,
    OAuthClientUserNotRegistered as OAuthClientUserNotRegistered,
    OAuthClientUserRequiresConfirmation as OAuthClientUserRequiresConfirmation,
    OAuthError as OAuthError,
    OAuthRejectedRequestError as OAuthRejectedRequestError,
)
from ..utils import create_registrationform as create_registrationform, fill_form as fill_form
from .authorized import authorized_handler as authorized_handler, extra_signup_handler as extra_signup_handler
from .base import base_disconnect_handler as base_disconnect_handler
from .decorators import can_extra_signup as can_extra_signup
from .token import response_token_setter as response_token_setter, token_session_key as token_session_key

def _oauth_error_handler(
    remote: OAuthRemoteApp, f: Callable[..., Response | str] | partial[Response | str], *args: Any, **kwargs: Any
) -> Response | str: ...
def oauth_resp_remote_error_handler(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
def oauth_remote_error_handler(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
def authorized_default_handler(resp: dict[str, str], remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def authorized_signup_handler(
    resp: dict[str, Any] | None, remote: OAuthRemoteApp, *args: Any, **kwargs: Any
) -> Response: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def signup_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response | str: ...
def _render_signup_form(remote: OAuthRemoteApp, form: ConfirmRegisterForm, account_info: dict[str, Any]) -> str: ...
def oauth2_handle_error(
    remote: OAuthRemoteApp, resp: dict[str, str], error_code: str, error_uri: str | None, error_description: str | None
) -> Response: ...
