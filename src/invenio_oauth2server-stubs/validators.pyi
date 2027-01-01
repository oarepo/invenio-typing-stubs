# Written by rpte-stubs. Put changes into stubs.toml, not here. 35ba48ec16db59c8
from invenio_oauth2server.forms import ClientForm
from wtforms.validators import URL
from wtforms_components.fields.html5 import StringField

def validate_redirect_uri(value: str) -> None: ...
def validate_scopes(value_list: list[str] | tuple[str]) -> bool: ...

class URLValidator(URL):
    def __call__(self, form: ClientForm, field: StringField) -> None: ...
