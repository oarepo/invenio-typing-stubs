# Written by rpte-stubs. Put changes into stubs.toml, not here. 55d34ef714a4f8d4
from flask.app import Flask
from flask_security.forms import (
    ConfirmRegisterForm,
    ForgotPasswordForm,
    Form,
    LoginForm,
    RegisterForm,
    SendConfirmationForm,
)
from flask_wtf import FlaskForm
from invenio_db import db as db
from invenio_i18n import gettext as _
from wtforms.fields.core import UnboundField

from .captcha import (
    AltchaField as AltchaField,
    has_legacy_recaptcha_config as has_legacy_recaptcha_config,
    is_altcha_enabled as is_altcha_enabled,
)
from .limiter import (
    enforce_forgot_password_limit as enforce_forgot_password_limit,
    enforce_login_limit as enforce_login_limit,
    enforce_send_confirmation_limit as enforce_send_confirmation_limit,
)
from .proxies import current_datastore as current_datastore
from .utils import validate_domain as validate_domain

def _add_altcha(
    Form: type[Form], app: Flask, name: str = "register"
) -> type[ConfirmRegisterForm | SendConfirmationForm]: ...

class RevokeForm(FlaskForm):
    sid_s: UnboundField

def confirm_register_form_factory(Form: type[ConfirmRegisterForm], app: Flask) -> type[ConfirmRegisterForm]: ...
def register_form_factory(Form: type[RegisterForm], app: Flask) -> type[RegisterForm]: ...
def login_form_factory(Form: type[LoginForm], app: Flask) -> type[LoginForm]: ...
def send_confirmation_form_factory(Form: type[SendConfirmationForm], app: Flask) -> type[SendConfirmationForm]: ...
def forgot_password_form_factory(Form: type[ForgotPasswordForm], app: Flask) -> type[ForgotPasswordForm]: ...
