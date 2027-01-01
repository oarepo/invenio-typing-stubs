# Written by rpte-stubs. Put changes into stubs.toml, not here. 87218e8ff87ab10b
from typing import Any

from invenio_records.dictutils import dict_lookup as dict_lookup, dict_set as dict_set
from invenio_users_resources.entity_resolvers import UserResolver as UserResolver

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
