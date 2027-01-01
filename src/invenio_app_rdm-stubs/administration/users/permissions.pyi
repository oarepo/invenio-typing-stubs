# Written by rpte-stubs. Put changes into stubs.toml, not here. 20cf339db7d09f0a
from flask_principal import Identity
from invenio_access import ActionNeed as ActionNeed, Permission as Permission

def can_access_user_administration(identity: Identity | None = None) -> bool: ...
