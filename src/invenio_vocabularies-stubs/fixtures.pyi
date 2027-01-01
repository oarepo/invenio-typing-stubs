# Written by rpte-stubs. Put changes into stubs.toml, not here. 79b45ae6e7be374d
from collections.abc import Generator
from pathlib import Path
from typing import Any

from invenio_vocabularies.datastreams.datastreams import StreamEntry
from invenio_vocabularies.records.models import VocabularyType

class VocabularyFixture:
    _filepath: Path

    def __init__(self, filepath: Path, delay: bool = True) -> None: ...
    def _load_vocabulary(self, config: dict[str, Any], delay: bool = True, **kwargs: Any) -> list[StreamEntry]: ...
    def _create_vocabulary(self, id_: str, pid_type: str, *args: Any, **kwargs: Any) -> VocabularyType: ...
    def load(self, *args: Any, **kwargs: Any) -> Generator[list[StreamEntry], None, None]: ...
