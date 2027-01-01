# Written by rpte-stubs. Put changes into stubs.toml, not here. fd40cc6298b47be9
import abc
from typing import Any

from _typeshed import Incomplete

type _JSON = dict[str, Any]

class SitemapSection(abc.ABC):
    @abc.abstractmethod
    def iter_entities(self) -> Incomplete: ...
    @abc.abstractmethod
    def to_dict(self, entity: Incomplete) -> _JSON: ...
