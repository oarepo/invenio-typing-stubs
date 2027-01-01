# Written by rpte-stubs. Put changes into stubs.toml, not here. 8aff81db7f3a0d4e
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from flask_oauthlib.client import OAuthRemoteApp
from invenio_accounts.models import Role as Role
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_db import db as db
from invenio_i18n import gettext as _

from ..models import RemoteAccount as RemoteAccount

def make_handler(
    f: Callable[..., Any] | str, remote: OAuthRemoteApp, with_response: bool = True
) -> Callable[..., Any]: ...
def authorized_handler(
    f: Callable[..., Response], authorized_response: Callable[[], dict[str, Any] | None]
) -> Callable[..., Response]: ...
def require_more_than_one_external_account(f: Callable[..., Response | None]) -> Callable[..., Response | None]: ...
def _role_needs_update(role_obj: Role, new_role_dict: dict[str, str]) -> bool: ...
def create_or_update_roles(groups: list[dict[str, str]], persist_every: int = 500) -> set[str]: ...
