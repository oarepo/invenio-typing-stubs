# Written by rpte-stubs. Put changes into stubs.toml, not here. a115ec28e726d3c3
from datetime import datetime
from typing import Any, Self

from flask_babel.speaklater import LazyString
from flask_login.mixins import AnonymousUserMixin, UserMixin
from invenio_accounts.models import User as User
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import Index as _Index
from sqlalchemy_utils.types.encrypted.encrypted_type import AesEngine
from werkzeug.local import LocalProxy

from .errors import ScopeDoesNotExists as ScopeDoesNotExists
from .proxies import current_oauth2server as current_oauth2server
from .validators import validate_redirect_uri as validate_redirect_uri, validate_scopes as validate_scopes

def secret_key() -> bytes: ...

class NoneAesEngine(AesEngine):
    def encrypt(self, value: str) -> str: ...
    def decrypt(self, value: str) -> str: ...

class OAuthUserProxy(object):
    _user: User | AnonymousUserMixin | LocalProxy[UserMixin] | None

    def __init__(self, user: User | AnonymousUserMixin | LocalProxy[UserMixin] | None) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    def __getstate__(self) -> str: ...
    def __setstate__(self, state: str) -> None: ...
    @property
    def id(self) -> str: ...
    def check_password(self, password: str) -> bool: ...
    @classmethod
    def get_current_user(cls) -> Self: ...

class Scope(object):
    id: str
    group: str
    help_text: LazyString
    is_internal: bool

    def __init__(self, id_: str, help_text: LazyString | str = "", group: str = "", internal: bool = False) -> None: ...

class Client(db.Model):
    __tablename__: str
    name: InstrumentedAttribute[str | None]
    description: InstrumentedAttribute[str | None]
    website: InstrumentedAttribute[Any]
    user_id: InstrumentedAttribute[int | None]
    client_id: InstrumentedAttribute[str]
    client_secret: InstrumentedAttribute[str]
    is_confidential: InstrumentedAttribute[bool | None]
    is_internal: InstrumentedAttribute[bool | None]
    _redirect_uris: InstrumentedAttribute[str | None]
    _default_scopes: InstrumentedAttribute[str | None]
    user: InstrumentedAttribute[User | None]

    @property
    def allowed_grant_types(self) -> set[str]: ...
    @property
    def allowed_response_types(self) -> set[str]: ...
    @property
    def client_type(self) -> str: ...
    @property
    def redirect_uris(self) -> list[str]: ...
    @redirect_uris.setter
    def redirect_uris(self, value: str) -> None: ...
    @property
    def default_redirect_uri(self) -> str: ...
    @property
    def default_scopes(self) -> list[str]: ...
    @default_scopes.setter
    def default_scopes(self, scopes: list[str] | tuple[str]) -> None: ...
    def validate_scopes(self, scopes: list[str]) -> bool: ...
    def gen_salt(self) -> None: ...
    def reset_client_id(self) -> None: ...
    def reset_client_secret(self) -> None: ...
    @property
    def get_users(self) -> int: ...

class Token(db.Model):
    __tablename__: str
    __table_args__: tuple[_Index, _Index]
    id: InstrumentedAttribute[int]
    client_id: InstrumentedAttribute[str]
    client: InstrumentedAttribute[Client]
    user_id: InstrumentedAttribute[int | None]
    user: InstrumentedAttribute[User | None]
    token_type: InstrumentedAttribute[str | None]
    access_token: InstrumentedAttribute[str | None]
    refresh_token: InstrumentedAttribute[str | None]
    expires: InstrumentedAttribute[datetime | None]
    _scopes: InstrumentedAttribute[str | None]
    is_personal: InstrumentedAttribute[bool | None]
    is_internal: InstrumentedAttribute[bool | None]

    @property
    def scopes(self) -> list[str]: ...
    @scopes.setter
    def scopes(self, scopes: list[str]) -> None: ...
    def get_visible_scopes(self) -> list[str]: ...
    @classmethod
    def create_personal(
        cls, name: str, user_id: int | str, scopes: list[str] | LocalProxy | None = None, is_internal: bool = False
    ) -> Token: ...
