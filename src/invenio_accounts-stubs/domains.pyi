# Written by rpte-stubs. Put changes into stubs.toml, not here. c4176c4e14989e1c
from flask.app import Flask
from invenio_accounts.models import User

from .models import DomainStatus as DomainStatus

def on_user_confirmed(app: Flask, user: User) -> None: ...
