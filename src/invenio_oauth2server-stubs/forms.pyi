# Written by rpte-stubs. Put changes into stubs.toml, not here. 14515a7aa5eda8a5
from typing import Any

from flask_wtf import FlaskForm as Form
from invenio_i18n import lazy_gettext as _
from markupsafe import Markup
from werkzeug.local import LocalProxy
from wtforms import fields
from wtforms.fields.choices import SelectMultipleField
from wtforms.fields.core import UnboundField
from wtforms_alchemy import model_form_factory

from .models import Client as Client
from .theme.semantic.form_styling import SelectSUI as SelectSUI
from .validators import URLValidator as URLValidator, validate_redirect_uri as validate_redirect_uri

def scopes_multi_checkbox(field: SelectMultipleField, **kwargs: Any) -> Markup: ...

class RedirectURIField(fields.TextAreaField):
    data: str

    def process_formdata(self, valuelist: list[str]) -> None: ...
    def process_data(self, value: list[str] | str) -> None: ...

class RedirectURIValidator(object):
    def __call__(self, form: ClientForm, field: RedirectURIField) -> None: ...

class ClientFormBase(model_form_factory(Form)):
    class Meta:
        model: type[Client]
        exclude: list[str]
        strip_string_fields: bool
        field_args: dict[str, dict[str, Any]]

class ClientForm(ClientFormBase):
    redirect_uris: UnboundField
    widget: LocalProxy
    is_confidential: UnboundField

class TokenForm(Form):
    name: UnboundField
    scopes: UnboundField
