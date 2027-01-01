# Written by rpte-stubs. Put changes into stubs.toml, not here. 798243964219e491
from flask.app import Flask
from flask_principal import Identity

def load_permissions_on_identity_loaded(sender: Flask, identity: Identity) -> None: ...
