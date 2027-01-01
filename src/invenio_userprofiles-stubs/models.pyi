# Written by rpte-stubs. Put changes into stubs.toml, not here. 6761659668c54c16
from typing import Any, Self

from invenio_accounts.models import User
from werkzeug.local import LocalProxy

class AnonymousUserProfile:
    @property
    def is_anonymous(self) -> bool: ...

class UserProfileProxy:
    _profile_attrs: list[str]
    _preferences_attrs: list[str]
    _read_only_attrs: list[str]
    _aliases: dict[str, str]

    def __init__(self, user: User | LocalProxy) -> None: ...
    def __getattr__(self, attr: str) -> Any: ...
    def __setattr__(self, attr: str, value: str) -> None: ...
    def __hasattr__(self, attr: str) -> bool | None: ...
    @classmethod
    def get_by_username(cls, username: str) -> Self: ...
    @classmethod
    def get_by_userid(cls, user_id: int) -> Self | None: ...

UserProfile = UserProfileProxy
