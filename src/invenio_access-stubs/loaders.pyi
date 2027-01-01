# Written by rpte-stubs. Put changes into stubs.toml, not here. c416b954271c1778
from flask.app import Flask
from flask_principal import Identity

from .permissions import any_user as any_user, authenticated_user as authenticated_user

def load_permissions_on_identity_loaded(sender: Flask, identity: Identity) -> None: ...
