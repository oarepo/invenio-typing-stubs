# Written by rpte-stubs. Put changes into stubs.toml, not here. 9ee6bd12f20450a3
from flask.app import Flask
from invenio_accounts.models import User

def on_user_confirmed(app: Flask, user: User) -> None: ...
