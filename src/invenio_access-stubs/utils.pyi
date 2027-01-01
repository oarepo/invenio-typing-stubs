# Written by rpte-stubs. Put changes into stubs.toml, not here. 2357f0c70014af39
from typing import Any

from flask_principal import Identity as Identity, RoleNeed as RoleNeed, UserNeed as UserNeed
from invenio_accounts.models import User
from werkzeug.local import LocalProxy

type _CurrentUser = User | LocalProxy[Any]

def get_identity(user: _CurrentUser) -> Identity: ...
