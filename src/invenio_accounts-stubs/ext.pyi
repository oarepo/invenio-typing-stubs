# Written by rpte-stubs. Put changes into stubs.toml, not here. a0fd41ceeda86c9b
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask_kvsession import KVSessionExtension
from flask_principal import AnonymousIdentity as AnonymousIdentity
from flask_security.core import Security as _Security, _SecurityState
from invenio_accounts.forms import (
    confirm_register_form_factory as confirm_register_form_factory,
    forgot_password_form_factory as forgot_password_form_factory,
    login_form_factory as login_form_factory,
    register_form_factory as register_form_factory,
    send_confirmation_form_factory as send_confirmation_form_factory,
)
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from invenio_theme.proxies import current_theme_icons as current_theme_icons
from simplekv import KeyValueStore
from werkzeug.utils import cached_property

from . import config as config
from .captcha import (
    is_altcha_enabled as is_altcha_enabled,
    warn_altcha_replay_unprotected as warn_altcha_replay_unprotected,
    warn_recaptcha_deprecated as warn_recaptcha_deprecated,
)
from .datastore import SessionAwareSQLAlchemyUserDatastore as SessionAwareSQLAlchemyUserDatastore
from .domains import on_user_confirmed as on_user_confirmed
from .hash import InvenioAesEncryptedEmail as InvenioAesEncryptedEmail
from .models import Role as Role, User as User
from .sessions import (
    csrf_token_reset as csrf_token_reset,
    login_listener as login_listener,
    logout_listener as logout_listener,
)
from .utils import obj_or_import_string as obj_or_import_string, set_session_info as set_session_info

class InvenioAccounts(object):
    security: _Security
    datastore: SessionAwareSQLAlchemyUserDatastore
    kvsession_extension: KVSessionExtension

    def __init__(self, app: Flask | None = None, sessionstore: KeyValueStore | None = None) -> None: ...
    @staticmethod
    def monkey_patch_flask_security() -> None: ...
    @cached_property
    def jwt_decode_factory(self) -> Callable[[str], dict[str, Any]]: ...
    @cached_property
    def jwt_creation_factory(self) -> Callable[..., str]: ...
    def register_anonymous_identity_loader(self, state: _SecurityState) -> None: ...
    def check_configuration_consistency(self, app: Flask) -> None: ...
    def init_app(
        self, app: Flask, sessionstore: KeyValueStore | None = None, register_blueprint: bool = True
    ) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def _enable_session_activity(self, app: Flask) -> None: ...

class InvenioAccountsREST(InvenioAccounts):
    def init_app(
        self, app: Flask, sessionstore: KeyValueStore | None = None, register_blueprint: bool = False
    ) -> None: ...

class InvenioAccountsUI(InvenioAccounts):
    def init_app(
        self, app: Flask, sessionstore: KeyValueStore | None = None, register_blueprint: bool = True
    ) -> None: ...
    def make_session_permanent(self, app: Flask) -> None: ...

def finalize_app(app: Flask) -> None: ...
def set_default_config(app: Flask) -> None: ...
def check_security_settings(app: Flask) -> None: ...
def init_menu(app: Flask) -> None: ...
