# Written by rpte-stubs. Put changes into stubs.toml, not here. 12cb3e49f80264f2
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask.wrappers import Response
from flask_oauthlib.client import OAuth as FlaskOAuth, OAuthRemoteApp
from flask_principal import identity_loaded as identity_loaded
from invenio_i18n import LazyString as LazyString, lazy_gettext as _
from invenio_oauthclient._compat import monkey_patch_werkzeug as monkey_patch_werkzeug
from invenio_theme.proxies import current_theme_icons as current_theme_icons

from . import config as config, handlers as handlers
from .utils import (
    load_or_import_from_config as load_or_import_from_config,
    load_user_role_needs as load_user_role_needs,
    obj_or_import_string as obj_or_import_string,
)

class _OAuthClientState(object):
    app: Flask
    handlers: dict[str, Callable[[], Response | str]]
    disconnect_handlers: dict[str, Callable[[], Response | str]]
    signup_handlers: dict[str, dict[str, Callable[..., Any]]]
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
