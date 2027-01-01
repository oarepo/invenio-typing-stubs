# Written by rpte-stubs. Put changes into stubs.toml, not here. 7439cc37883f5cbc
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification
from invenio_records.dictutils import dict_lookup as dict_lookup, dict_set as dict_set

from ...registry import EntityResolverRegistry as EntityResolverRegistry

class ContextGenerator(ABC):
    @abstractmethod
    def __call__(self, notification: Notification) -> Notification: ...

class EntityResolverContextGenerator(ContextGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification) -> Notification: ...

EntityResolve = EntityResolverContextGenerator
