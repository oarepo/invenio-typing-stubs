# Written by rpte-stubs. Put changes into stubs.toml, not here. 8298e63f46b643e5
from abc import ABC, abstractmethod

from invenio_notifications.models import Notification

class ContextGenerator(ABC):
    @abstractmethod
    def __call__(self, notification: Notification) -> Notification: ...

class EntityResolverContextGenerator(ContextGenerator):
    key: str

    def __init__(self, key: str) -> None: ...
    def __call__(self, notification: Notification) -> Notification: ...

EntityResolve = EntityResolverContextGenerator
