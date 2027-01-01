# Written by rpte-stubs. Put changes into stubs.toml, not here. 6db078e6a17c0133
from collections.abc import Mapping
from typing import Any

from flask.wrappers import Response
from flask_security.core import _SecurityState
from flask_security.forms import ConfirmRegisterForm
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_accounts.models import User as User
from invenio_accounts.utils import register_user as register_user
from werkzeug.local import LocalProxy

from .models import RemoteAccount as RemoteAccount, RemoteToken as RemoteToken, UserIdentity as UserIdentity
from .utils import (
    fill_form as fill_form,
    filter_user_info as filter_user_info,
    patch_dictionary as patch_dictionary,
    remove_csrf_tokens as remove_csrf_tokens,
    remove_none_values as remove_none_values,
)

type _CurrentUser = User | LocalProxy[Any]

_security: _SecurityState
_datastore: SessionAwareSQLAlchemyUserDatastore

def _commit(response: Response | None = None) -> Response: ...
def _get_external_id(account_info: dict[str, Any]) -> dict[str, str] | None: ...
def oauth_get_user(
    client_id: str, account_info: dict[str, Any] | None = None, access_token: str | None = None
) -> User | None: ...
def oauth_authenticate(
    client_id: str, user: _CurrentUser, require_existing_link: bool = False, require_user_confirmation: bool = False
) -> bool: ...
def oauth_register(
    form: ConfirmRegisterForm,
    user_info: dict[str, Any] | None = None,
    precedence_mask: dict[str, Any] | None = None,
    signup_options: dict[str, bool] = ...,
) -> User | None: ...
def oauth_link_external_id(user: _CurrentUser, external_id: Mapping[str, Any] | None = None) -> None: ...
def oauth_unlink_external_id(external_id: dict[str, str]) -> None: ...
