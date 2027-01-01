# Written by rpte-stubs. Put changes into stubs.toml, not here. d7ccba57c85e6f68
from flask_principal import Identity as Identity, RoleNeed as RoleNeed, UserNeed as UserNeed
from invenio_accounts.models import User

def get_identity(user: User) -> Identity: ...
