# Written by rpte-stubs. Put changes into stubs.toml, not here. 2880030b69b8bc51
from collections.abc import Callable
from typing import Any

from invenio_pidstore.fetchers import FetchedPID
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from lxml.etree import _Element

from .base import PreprocessorMixin, SerializerMixinInterface
from .marshmallow import MarshmallowMixin

class DublinCoreSerializer(SerializerMixinInterface, MarshmallowMixin, PreprocessorMixin):
    def serialize(
        self, pid: PersistentIdentifier, record: Record, links_factory: Callable[..., dict[str, str]] | None = None
    ) -> str: ...
    def serialize_search(
        self,
        pid_fetcher: Callable[[str, dict[str, Any]], PersistentIdentifier | FetchedPID],
        search_result: dict[str, dict[str, Any]],
        links: dict[str, str] | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
    ) -> str: ...
    def serialize_oaipmh(self, pid: PersistentIdentifier, record: dict[str, Any]) -> _Element: ...
