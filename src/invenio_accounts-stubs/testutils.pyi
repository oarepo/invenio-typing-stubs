# Written by rpte-stubs. Put changes into stubs.toml, not here. df919153373a178f
from typing import Any

from _typeshed import Incomplete
from flask.testing import FlaskClient
from flask_kvsession import SessionID
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_accounts.models import User
from werkzeug.test import TestResponse

_datastore: SessionAwareSQLAlchemyUserDatastore

def create_test_user(email: str, password: str | None = "123456", **kwargs: Any) -> User: ...
def login_user_via_session(client: FlaskClient, user: User | None = None, email: str | None = None) -> None: ...
def login_user_via_view(
    client: FlaskClient,
    email: str | None = None,
    password: str | None = None,
    user: User | None = None,
    login_url: str | None = None,
) -> TestResponse: ...
def client_authenticated(client: FlaskClient, test_url: str | None = None) -> bool: ...
def webdriver_authenticated(webdriver: Incomplete, test_url: str | None = None) -> bool: ...
def unserialize_session(sid_s: str) -> SessionID: ...
