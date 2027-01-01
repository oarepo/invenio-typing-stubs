# Written by rpte-stubs. Put changes into stubs.toml, not here. fbd7820bdf21f9af
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask.wrappers import Response
from flask_oauthlib.client import OAuth as FlaskOAuth, OAuthRemoteApp

from . import handlers

class _OAuthClientState(object):
    app: Flask
    handlers: dict[str, Callable[[], Response | str]]
    disconnect_handlers: dict[str, Callable[[], Response | str]]
    signup_handlers: dict[str, dict[str, Callable[..., dict[str, Any] | list[str] | Response | str | None]]]
    remote_app_response_handler: dict[
        str, Callable[[OAuthRemoteApp, str, dict[str, Any] | None], Response | str | None]
    ]
    oauth: FlaskOAuth
    default_response_handler: Callable[[str, dict[str, Any] | None], Response | str | None]

    def __init__(
        self,
        app: Flask,
        remote_app_config_key: str,
        default_disconnect_handler: Callable[[OAuthRemoteApp], Response | str],
        default_authorized_handler: Callable[[dict[str, Any] | None, OAuthRemoteApp], Response | str],
        default_remote_app_response_handler: Callable[[OAuthRemoteApp, str, dict[str, Any] | None], Response | str]
        | None = None,
        default_response_handler: Callable[[str, dict[str, Any] | None], Response | str] | None = None,
    ) -> None: ...
    def init_config(self, app: Flask) -> None: ...

class InvenioOAuthClient(object):
    _state: _OAuthClientState

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> _OAuthClientState: ...

class InvenioOAuthClientREST(object):
    _state: _OAuthClientState

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> _OAuthClientState: ...

def finalize_app(app: Flask) -> None: ...
def override_template_configuration(app: Flask) -> None: ...
def init_index_menu(app: Flask) -> None: ...
def post_ext_init(app: Flask) -> None: ...
