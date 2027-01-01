# Written by rpte-stubs. Put changes into stubs.toml, not here. 4885172ebb1f1a6f
from _io import BytesIO
from collections.abc import Iterator, Mapping
from io import IOBase
from tarfile import TarFile
from typing import Any
from zipfile import ZipFile

from idutils import normalize_ror as normalize_ror
from invenio_vocabularies.contrib.common.utils import (
    DOIFileFetchError as DOIFileFetchError,
    fetch_doi_file as fetch_doi_file,
)
from invenio_vocabularies.datastreams.datastreams import StreamEntry
from invenio_vocabularies.datastreams.errors import ReaderError as ReaderError, TransformerError as TransformerError
from invenio_vocabularies.datastreams.readers import BaseReader as BaseReader
from invenio_vocabularies.datastreams.transformers import BaseTransformer as BaseTransformer
from invenio_vocabularies.datastreams.writers import BaseWriter

ROR_DATA_DUMP_DOI: str

class RORHTTPReader(BaseReader):
    _since: str | None

    def __init__(
        self, origin: str | None = None, mode: str = "r", since: str | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _iter(self, fp: Any, *args: Any, **kwargs: Any) -> Any: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Iterator[BytesIO]: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[RORHTTPReader]]

class RORTransformer(BaseTransformer):
    vocab_schemes: Mapping[str, Any] | None
    funder_fundref_doi_prefix: str | None

    def __init__(
        self,
        *args: Any,
        vocab_schemes: Mapping[str, Any] | None = None,
        funder_fundref_doi_prefix: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[RORTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[BaseWriter]]
