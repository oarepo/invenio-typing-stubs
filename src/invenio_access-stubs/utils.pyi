# Written by rpte-stubs. Put changes into stubs.toml, not here. b0968d93836550db
from flask_principal import Identity
from invenio_accounts.models import User

def get_identity(user: User) -> Identity: ...
