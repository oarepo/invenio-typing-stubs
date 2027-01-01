# Written by rpte-stubs. Put changes into stubs.toml, not here. 879365a54d14aeac
from _io import BytesIO
from collections.abc import Callable, Generator
from io import IOBase
from re import Match
from tarfile import TarFile
from typing import Any, Never
from zipfile import ZipFile

from flask_babel.speaklater import LazyString
from invenio_vocabularies.datastreams.datastreams import StreamEntry
from invenio_vocabularies.datastreams.readers import BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

ROR_DATA_DUMP_DOI: str

class RORHTTPReader(BaseReader):
    _since: str | None

    def __init__(
        self, origin: str | None = None, mode: str = "r", since: str | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _iter(self, fp: bytes | str | IOBase | TarFile | ZipFile, *args: Any, **kwargs: Any) -> Never: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[BytesIO, None, None]: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[RORHTTPReader]]

class RORTransformer(BaseTransformer):
    vocab_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]]
    funder_fundref_doi_prefix: str | None

    def __init__(
        self,
        *args: Any,
        vocab_schemes: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]] | None = None,
        funder_fundref_doi_prefix: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[RORTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[BaseWriter]]
