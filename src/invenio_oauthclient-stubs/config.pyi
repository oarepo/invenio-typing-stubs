# Written by rpte-stubs. Put changes into stubs.toml, not here. 6a4180f3108552bb
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response
from invenio_oauthclient.utils import _create_registrationform as _create_registrationform

OAUTHCLIENT_REMOTE_APPS: dict[str, dict[str, Incomplete]]
OAUTHCLIENT_SESSION_KEY_PREFIX: str
OAUTHCLIENT_STATE_EXPIRES: int
OAUTHCLIENT_STATE_ENABLED: bool

OAUTHCLIENT_SIGNUP_FORM = _create_registrationform

OAUTHCLIENT_SIGNUP_TEMPLATE: str
OAUTHCLIENT_REST_REMOTE_APPS: dict[str, dict[str, Incomplete]]
OAUTHCLIENT_REST_DEFAULT_ERROR_REDIRECT_URL: str
OAUTHCLIENT_REST_DEFAULT_RESPONSE_HANDLER: str | Callable[[str, dict[str, Any] | None], Response | str] | None
OAUTHCLIENT_AUTO_REDIRECT_TO_EXTERNAL_LOGIN: bool
OAUTHCLIENT_TOKEN_EXPIRES_LEEWAY: int
