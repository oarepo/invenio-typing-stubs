# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c6cdb6927ba8848
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from invenio_access.permissions import system_identity as system_identity
from invenio_vocabularies.datastreams.datastreams import StreamEntry
from invenio_vocabularies.records.models import VocabularyType

from .datastreams.factories import DataStreamFactory as DataStreamFactory
from .proxies import current_service as current_service

class VocabularyFixture:
    _filepath: Path

    def __init__(self, filepath: Path, delay: bool = True) -> None: ...
    def _load_vocabulary(self, config: dict[str, Any], delay: bool = True, **kwargs: Any) -> list[StreamEntry]: ...
    def _create_vocabulary(self, id_: str, pid_type: str, *args: Any, **kwargs: Any) -> VocabularyType: ...
    def load(self, *args: Any, **kwargs: Any) -> Iterator[list[StreamEntry]]: ...
