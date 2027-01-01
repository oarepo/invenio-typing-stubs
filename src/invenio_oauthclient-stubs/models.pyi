# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ff37de5294efcf2
from datetime import datetime
from typing import Any

from invenio_accounts.models import User as User, UserIdentity
from invenio_db import db as db
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import UniqueConstraint

def _secret_key() -> str: ...

class RemoteAccount(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[UniqueConstraint]
    id: InstrumentedAttribute[int]
    user_id: InstrumentedAttribute[int]
    client_id: InstrumentedAttribute[str]
    extra_data: InstrumentedAttribute[Any]
    user: InstrumentedAttribute[User]

    @classmethod
    def get(cls, user_id: int | str, client_id: str) -> RemoteAccount | None: ...
    @classmethod
    def create(cls, user_id: int | str, client_id: str, extra_data: dict[str, str] | None) -> RemoteAccount: ...
    def delete(self) -> None: ...
    def __repr__(self) -> str: ...

class RemoteToken(db.Model, db.Timestamp):
    __tablename__: str
    id_remote_account: InstrumentedAttribute[int]
    token_type: InstrumentedAttribute[str]
    access_token: InstrumentedAttribute[str]
    refresh_token: InstrumentedAttribute[str | None]
    expires: InstrumentedAttribute[datetime | None]
    secret: InstrumentedAttribute[str]
    remote_account: InstrumentedAttribute[RemoteAccount]

    @property
    def is_expired(self) -> bool: ...
    def __repr__(self) -> str: ...
    def token(self) -> tuple[str, str]: ...
    def update_token(
        self, token: str, secret: str, refresh_token: str | None = None, expires: datetime | None = None
    ) -> None: ...
    def refresh_access_token(self) -> None: ...
    @classmethod
    def get(
        cls, user_id: int | str, client_id: str, token_type: str = "", access_token: str | None = None
    ) -> RemoteToken | None: ...
    @classmethod
    def get_by_token(cls, client_id: str, access_token: str, token_type: str = "") -> RemoteToken | None: ...
    @classmethod
    def create(
        cls,
        user_id: int,
        client_id: str,
        token: str,
        secret: str,
        token_type: str = "",
        extra_data: dict[str, Any] | None = None,
        refresh_token: str | None = None,
        expires: datetime | None = None,
    ) -> RemoteToken: ...

__all__ = ("RemoteAccount", "RemoteToken", "UserIdentity")
