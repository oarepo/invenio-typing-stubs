# Written by rpte-stubs. Put changes into stubs.toml, not here. 85b40ec64a60854b
from collections.abc import Callable, Iterator
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_rest.serializer import MarshmalDict

from .base import PreprocessorMixin as PreprocessorMixin, SerializerMixinInterface as SerializerMixinInterface
from .marshmallow import MarshmallowMixin as MarshmallowMixin

class Line(object):
    _line: str | None

    def __init__(self) -> None: ...
    def write(self, line: str) -> None: ...
    def read(self) -> str: ...

class CSVSerializer(SerializerMixinInterface, MarshmallowMixin, PreprocessorMixin):
    csv_excluded_fields: list[str]
    csv_included_fields: list[str]
    header_separator: str

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def serialize(
        self, pid: PersistentIdentifier, record: Record, links_factory: Callable[..., dict[str, str]] | None = None
    ) -> Iterator[str]: ...
    def serialize_search(
        self,
        pid_fetcher: Callable[[str, dict[str, Any]], PersistentIdentifier],
        search_result: dict[str, dict[str, Any]],
        links: dict[str, str] | None = None,
        item_links_factory: Callable[..., dict[str, str]] | None = None,
    ) -> Iterator[str]: ...
    def process_dict(self, dictionary: MarshmalDict) -> dict[str, int | str]: ...
    def _format_csv(self, records: list[dict[str, int | str]]) -> Iterator[str]: ...
    def _flatten(
        self, value: dict[str, str] | int | MarshmalDict | list[dict[str, str] | str] | str, parent_key: str = ""
    ) -> dict[str, int | str]: ...
    def key_in_field(self, key: str, fields: list[str]) -> bool: ...
