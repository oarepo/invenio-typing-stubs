# Written by rpte-stubs. Put changes into stubs.toml, not here. f1562d0d431dc561
from typing import Any

from flask.wrappers import Response
from flask_security.core import _SecurityState
from flask_security.forms import ConfirmRegisterForm
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_accounts.models import User

_security: _SecurityState
_datastore: SessionAwareSQLAlchemyUserDatastore

def _commit(response: Response | None = None) -> Response: ...
def _get_external_id(account_info: dict[str, Any]) -> dict[str, str] | None: ...
def oauth_get_user(
    client_id: str, account_info: dict[str, Any] | None = None, access_token: str | None = None
) -> User | None: ...
def oauth_authenticate(
    client_id: str, user: User, require_existing_link: bool = False, require_user_confirmation: bool = False
) -> bool: ...
def oauth_register(
    form: ConfirmRegisterForm,
    user_info: dict[str, Any] | None = None,
    precedence_mask: dict[str, Any] | None = None,
    signup_options: dict[str, bool] = ...,
) -> User | None: ...
def oauth_link_external_id(user: User, external_id: dict[str, str] | None = None) -> None: ...
def oauth_unlink_external_id(external_id: dict[str, str]) -> None: ...
