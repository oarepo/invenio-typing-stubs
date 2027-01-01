# Written by rpte-stubs. Put changes into stubs.toml, not here. d627bef5dcf0bde0
from collections.abc import Callable
from typing import Any

from invenio_pidstore.fetchers import FetchedPID
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

from .base import PreprocessorMixin, SerializerMixinInterface
from .marshmallow import MarshmallowMixin

class JSONSerializerMixin(SerializerMixinInterface):
    @staticmethod
    def _format_args() -> dict[str, Any]: ...
    def serialize(
        self,
        pid: PersistentIdentifier,
        record: Record,
        links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> str: ...
    def serialize_search(
        self,
        pid_fetcher: Callable[[str, dict[str, Any]], PersistentIdentifier | FetchedPID],
        search_result: dict[str, Any],
        links: dict[str, str] | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> str: ...

class JSONSerializer(JSONSerializerMixin, MarshmallowMixin, PreprocessorMixin): ...
