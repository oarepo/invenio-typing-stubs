# Written by rpte-stubs. Put changes into stubs.toml, not here. c9a5f0178732d00d
from collections.abc import Callable, Generator
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from lxml.etree import _Element

class SerializerMixinInterface(object):
    def serialize(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> str | Generator[str, None, None]: ...
    def serialize_search(
        self,
        pid_fetcher: Callable[[str, dict[str, Any]], PersistentIdentifier],
        search_result: dict[str, Any],
        links: dict[str, str] | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> str | Generator[str, None, None]: ...
    def serialize_oaipmh(self, pid: PersistentIdentifier, record: dict[str, Any]) -> _Element: ...

class TransformerMixinInterface(object):
    def transform_record(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    def transform_search_hit(
        self,
        pid: PersistentIdentifier,
        record_hit: dict[str, Any],
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...

class PreprocessorMixinInterface(object):
    def preprocess_record(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    @staticmethod
    def preprocess_search_hit(
        pid: PersistentIdentifier,
        record_hit: dict[str, Any],
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...

class PreprocessorMixin(PreprocessorMixinInterface):
    replace_refs: bool

    def __init__(self, replace_refs: bool = False, **kwargs: Any) -> None: ...
    def preprocess_record(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
    @staticmethod
    def preprocess_search_hit(
        pid: PersistentIdentifier,
        record_hit: dict[str, Any],
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]: ...
