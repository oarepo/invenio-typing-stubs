# Written by rpte-stubs. Put changes into stubs.toml, not here. 5ea6cdfba6046446
from types import EllipsisType
from typing import Any, Callable

from flask_security.forms import ConfirmRegisterForm, RegisterForm
from flask_wtf import FlaskForm
from invenio_accounts.models import User
from invenio_accounts.utils import validate_username as validate_username
from invenio_i18n import lazy_gettext as _
from werkzeug.datastructures.structures import ImmutableMultiDict
from werkzeug.local import LocalProxy
from wtforms.fields.choices import RadioField as _RadioField, SelectField as _SelectField
from wtforms.fields.core import UnboundField
from wtforms.fields.simple import StringField as _StringField, SubmitField as _SubmitField

from .models import UserProfileProxy as UserProfileProxy

def strip_filter(text: str | None) -> str | None: ...
def current_user_email(form: EmailProfileForm, field: _StringField) -> None: ...

class ProfileForm(FlaskForm):
    profile_proxy_cls: type[UserProfileProxy]
    username: UnboundField | _StringField
    full_name: UnboundField | _StringField
    affiliations: UnboundField | _StringField

    def __init__(self, formdata: EllipsisType | None = ..., **kwargs: Any) -> None: ...
    def validate_username(self, field: _StringField) -> None: ...
    def process(
        self,
        formdata: ImmutableMultiDict | None = None,
        obj: User | LocalProxy | None = None,
        data: dict[str, Any] | None = None,
        extra_filters: dict[str, list[Callable[[Any], Any]]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def populate_obj(self, user: User | LocalProxy) -> None: ...

class EmailProfileForm(ProfileForm):
    email: UnboundField | _StringField
    email_repeat: UnboundField | _StringField

class VerificationForm(FlaskForm):
    send_verification_email: UnboundField | _SubmitField

def register_form_factory(Form: type[RegisterForm]) -> type[RegisterForm]: ...

class PreferencesForm(FlaskForm):
    profile_proxy_cls: type[UserProfileProxy]
    visibility: _RadioField | UnboundField
    email_visibility: _RadioField | UnboundField
    locale: LocalProxy | _SelectField

    def process(
        self,
        formdata: ImmutableMultiDict | None = None,
        obj: User | LocalProxy | None = None,
        data: dict[str, Any] | None = None,
        extra_filters: dict[str, list[Callable[[Any], Any]]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def populate_obj(self, user: LocalProxy) -> None: ...

def confirm_register_form_factory(Form: type[ConfirmRegisterForm]) -> type[ConfirmRegisterForm]: ...
def confirm_register_form_preferences_factory(Form: type[ConfirmRegisterForm]) -> type[ConfirmRegisterForm]: ...
def _update_with_csrf_disabled(d: dict[str, Any] | None = None) -> dict[str, Any]: ...
