# Written by rpte-stubs. Put changes into stubs.toml, not here. 6a47b39bc68de5b6
from typing import Any

from invenio_users_resources.entity_resolvers import UserResolver

class UserContext(object):
    key: str
    resolver: UserResolver

    def __init__(self, key: str = "user") -> None: ...
    def __call__(self, data: dict[str, Any], lookup_key: str = "user_id", **kwargs: Any) -> None: ...

class RecordContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class ParentContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class RequestContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...
