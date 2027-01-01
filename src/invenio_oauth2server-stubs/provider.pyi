# Written by rpte-stubs. Put changes into stubs.toml, not here. d38a94000885f76b
from typing import Any

from flask_oauthlib.provider.oauth2 import OAuth2Provider as _OAuth2Provider
from flask_principal import Identity as Identity, identity_changed as identity_changed
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_accounts.models import User
from invenio_db import db as db
from oauthlib.common import Request
from oauthlib.oauth2.rfc6749.tokens import OAuth2Token

from .models import Client as Client, Token as Token
from .scopes import email_scope as email_scope

oauth2: _OAuth2Provider
datastore: SessionAwareSQLAlchemyUserDatastore

@oauth2.usergetter
def get_user(email: str, password: str, *args: Any, **kwargs: Any) -> User | None: ...
@oauth2.tokengetter
def get_token(access_token: str | None = None, refresh_token: str | None = None) -> Token | None: ...
@oauth2.clientgetter
def get_client(client_id: str) -> Client: ...
@oauth2.tokensetter
def save_token(token: OAuth2Token, request: Request, *args: Any, **kwargs: Any) -> Token: ...
@oauth2.after_request
def login_oauth2_user(valid: bool, oauth: Request) -> tuple[bool, Request]: ...
