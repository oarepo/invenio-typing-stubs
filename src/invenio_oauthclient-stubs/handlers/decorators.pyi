# Written by rpte-stubs. Put changes into stubs.toml, not here. a762e20b03676375
from collections.abc import Callable

from flask.wrappers import Response

from ..errors import (
    OAuthClientAlreadyAuthorized as OAuthClientAlreadyAuthorized,
    OAuthClientMustRedirectLogin as OAuthClientMustRedirectLogin,
    OAuthClientTokenNotFound as OAuthClientTokenNotFound,
)
from .token import token_getter as token_getter, token_session_key as token_session_key

def can_extra_signup(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
