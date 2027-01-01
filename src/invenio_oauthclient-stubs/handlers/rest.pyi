# Written by rpte-stubs. Put changes into stubs.toml, not here. 1c0d12e9cf95fa56
from collections.abc import Callable
from functools import partial
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from invenio_db import db as db
from invenio_i18n import gettext as _

from ..errors import (
    AlreadyLinkedError as AlreadyLinkedError,
    OAuthClientAlreadyAuthorized as OAuthClientAlreadyAuthorized,
    OAuthClientError as OAuthClientError,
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
from ..proxies import current_oauthclient as current_oauthclient
from ..utils import (
    create_csrf_disabled_registrationform as create_csrf_disabled_registrationform,
    fill_form as fill_form,
)
from .authorized import authorized_handler as authorized_handler, extra_signup_handler as extra_signup_handler
from .base import base_disconnect_handler as base_disconnect_handler
from .decorators import can_extra_signup as can_extra_signup
from .token import response_token_setter as response_token_setter

def response_handler_postmessage(
    remote: OAuthRemoteApp, url: str, payload: dict[str, int | str] | None = None
) -> str: ...
def default_response_handler(url: str, payload: dict[str, Any] | None = None) -> Response: ...
def default_remote_response_handler(
    remote: OAuthRemoteApp, url: str, payload: dict[str, Any] | None = None
) -> Response: ...
def response_handler(
    remote: OAuthRemoteApp | None, url: str, payload: dict[str, Any] | None = None
) -> Response | str: ...
def _oauth_error_handler(
    remote: OAuthRemoteApp, f: Callable[..., Response | str] | partial[Response | str], *args: Any, **kwargs: Any
) -> Response | str: ...
def oauth_resp_remote_error_handler(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
def oauth_remote_error_handler(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
def authorized_default_handler(resp: dict[str, str], remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def authorized_signup_handler(
    resp: dict[str, int | str] | None, remote: OAuthRemoteApp, *args: Any, **kwargs: Any
) -> Response: ...
def disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
def signup_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> Response: ...
