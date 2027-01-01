# Written by rpte-stubs. Put changes into stubs.toml, not here. 0a109039217896dd
from flask_principal import Identity

def can_access_user_administration(identity: Identity | None = None) -> bool: ...
