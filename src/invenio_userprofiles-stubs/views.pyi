# Written by rpte-stubs. Put changes into stubs.toml, not here. 426a840034321390
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask_login import login_required
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _

from .forms import (
    EmailProfileForm as EmailProfileForm,
    PreferencesForm as PreferencesForm,
    ProfileForm as ProfileForm,
    VerificationForm as VerificationForm,
)
from .models import UserProfileProxy as UserProfileProxy

def create_blueprint(app: Flask) -> _Blueprint: ...
@login_required
def profile() -> str: ...
def profile_form_factory() -> EmailProfileForm: ...
def handle_verification_form(form: VerificationForm) -> None: ...
def handle_profile_form(form: ProfileForm) -> None: ...
def handle_preferences_form(form: PreferencesForm) -> None: ...
