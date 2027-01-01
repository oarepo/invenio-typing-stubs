# Written by rpte-stubs. Put changes into stubs.toml, not here. 59414bfabfd880d4
from _io import BytesIO
from collections.abc import Generator
from io import IOBase
from tarfile import TarFile
from typing import Any, NoReturn
from zipfile import ZipFile

from invenio_vocabularies.datastreams.readers import BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

class OpenAIREHTTPReader(BaseReader):
    tar_hrefs: list[str] | None

    def __init__(
        self, origin: str | None = None, mode: str = "r", tar_hrefs: list[str] | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _iter(self, fp: bytes | str | IOBase | TarFile | ZipFile, *args: Any, **kwargs: Any) -> NoReturn: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[BytesIO, None, None]: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[OpenAIREHTTPReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[BaseTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[BaseWriter]]
