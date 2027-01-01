# Written by rpte-stubs. Put changes into stubs.toml, not here. 29faa1e7c5262889
from typing import Any

from flask_babel.speaklater import LazyString
from flask_oauthlib.client import OAuthRemoteApp, OAuthResponse
from invenio_accounts.errors import AlreadyLinkedError as AlreadyLinkedError
from invenio_accounts.models import User

class OAuthError(Exception):
    message: LazyString | str
    remote: OAuthRemoteApp | None

    def __init__(self, message: LazyString | str, remote: OAuthRemoteApp) -> None: ...

class OAuthResponseError(OAuthError):
    response: dict[str, str] | OAuthRemoteApp | OAuthResponse | None

    def __init__(
        self,
        message: LazyString | str,
        remote: OAuthRemoteApp | None,
        response: dict[str, str] | OAuthRemoteApp | OAuthResponse | None,
    ) -> None: ...

class OAuthRejectedRequestError(OAuthResponseError): ...

class OAuthClientError(OAuthResponseError):
    code: str
    uri: str | None
    description: str | None

    def __init__(self, message: str, remote: OAuthRemoteApp, response: dict[str, str]) -> None: ...

class OAuthCERNRejectedAccountError(OAuthResponseError): ...
class OAuthKeycloakUserInfoError(OAuthResponseError): ...
class OAuthClientUnAuthorized(Exception): ...
class OAuthClientAlreadyAuthorized(Exception): ...
class OAuthClientTokenNotFound(Exception): ...
class OAuthClientUserNotRegistered(Exception): ...
class OAuthClientTokenNotSet(Exception): ...
class OAuthClientMustRedirectSignup(Exception): ...
class OAuthClientMustRedirectLogin(Exception): ...

class OAuthClientLinkOnlySignup(Exception):
    remote_name: str

    def __init__(self, remote_name: str, *args: Any) -> None: ...

class OAuthRemoteNotFound(Exception): ...

class OAuthClientUserRequiresConfirmation(Exception):
    user: User

    def __init__(self, user: User, *args: Any, **kwargs: Any) -> None: ...
