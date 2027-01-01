# Written by rpte-stubs. Put changes into stubs.toml, not here. 38ebebd3099ea155
from collections.abc import Callable
from types import ModuleType
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record as Record
from lxml.etree import _Element

from .base import PreprocessorMixin as PreprocessorMixin
from .marshmallow import MarshmallowMixin as MarshmallowMixin

class BaseDataCiteSerializer(MarshmallowMixin, PreprocessorMixin):
    schema: ModuleType | None
    version: str | None

    def serialize(
        self, pid: PersistentIdentifier, record: Record, links_factory: Callable[..., dict[str, str]] | None = None
    ) -> str: ...
    def serialize_search(
        self,
        pid_fetcher: Callable[[str, dict[str, Any]], PersistentIdentifier],
        search_result: dict[str, dict[str, Any]],
        links: dict[str, str] | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
    ) -> str: ...
    def serialize_oaipmh(self, pid: PersistentIdentifier, record: dict[str, Any]) -> _Element: ...

class DataCite40Serializer(BaseDataCiteSerializer):
    schema: ModuleType
    version: str

class DataCite41Serializer(BaseDataCiteSerializer):
    schema: ModuleType
    version: str

class OAIDataCiteSerializer(object):
    serializer: DataCite40Serializer | DataCite41Serializer
    datacentre: str
    is_reference_quality: str

    def __init__(
        self,
        serializer: BaseDataCiteSerializer | None = None,
        datacentre: str | None = None,
        is_reference_quality: str = "true",
    ) -> None: ...
    def serialize_oaipmh(self, pid: PersistentIdentifier, record: dict[str, Any]) -> _Element: ...
