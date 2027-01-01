# Written by rpte-stubs. Put changes into stubs.toml, not here. 9d32224e6a6c6912
from invenio_oauth2server.forms import ClientForm
from wtforms.validators import URL
from wtforms_components.fields.html5 import StringField

from .errors import ScopeDoesNotExists as ScopeDoesNotExists
from .proxies import current_oauth2server as current_oauth2server

def validate_redirect_uri(value: str) -> None: ...
def validate_scopes(value_list: list[str] | tuple[str]) -> bool: ...

class URLValidator(URL):
    def __call__(self, form: ClientForm, field: StringField) -> None: ...
