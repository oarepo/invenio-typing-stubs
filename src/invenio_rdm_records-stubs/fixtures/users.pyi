# Written by rpte-stubs. Put changes into stubs.toml, not here. 639aec059c7411d6
from typing import Any

from invenio_access.models import ActionUsers as ActionUsers
from invenio_access.proxies import current_access as current_access
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_db import db as db
from invenio_users_resources.services.users.tasks import reindex_users as reindex_users

from .fixture import FixtureMixin as FixtureMixin

class UsersFixture(FixtureMixin):
    def _get_password(self, email: str, entry: dict[str, Any]) -> str: ...
    def create(self, entry: dict[str, Any]) -> None: ...
