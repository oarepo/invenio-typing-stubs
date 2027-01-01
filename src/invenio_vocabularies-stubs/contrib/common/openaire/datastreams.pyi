# Written by rpte-stubs. Put changes into stubs.toml, not here. 499ceeaaf99c9d2a
from _io import BytesIO
from collections.abc import Iterator
from io import IOBase
from tarfile import TarFile
from typing import Any
from zipfile import ZipFile

from invenio_vocabularies.contrib.common.utils import (
    DOIFileFetchError as DOIFileFetchError,
    fetch_doi_file as fetch_doi_file,
)
from invenio_vocabularies.datastreams.errors import ReaderError as ReaderError
from invenio_vocabularies.datastreams.readers import BaseReader as BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

class OpenAIREHTTPReader(BaseReader):
    tar_hrefs: list[str] | None

    def __init__(
        self, origin: str | None = None, mode: str = "r", tar_hrefs: list[str] | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _iter(self, fp: Any, *args: Any, **kwargs: Any) -> Any: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Iterator[BytesIO]: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[OpenAIREHTTPReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[BaseTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[BaseWriter]]
