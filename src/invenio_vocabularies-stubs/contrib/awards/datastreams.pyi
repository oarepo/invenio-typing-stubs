# Written by rpte-stubs. Put changes into stubs.toml, not here. d97acb3d50d0eccf
from collections.abc import Iterator
from io import BytesIO
from typing import Any

from _typeshed import Incomplete
from idutils import is_doi as is_doi
from invenio_access.permissions import system_identity as system_identity
from invenio_i18n import lazy_gettext as _
from invenio_vocabularies.contrib.common.utils import (
    DOIFileFetchError as DOIFileFetchError,
    fetch_doi_file as fetch_doi_file,
)
from invenio_vocabularies.datastreams.datastreams import StreamEntry

from ...datastreams.errors import ReaderError as ReaderError, TransformerError as TransformerError
from ...datastreams.readers import BaseReader as BaseReader
from ...datastreams.transformers import BaseTransformer as BaseTransformer
from ...datastreams.writers import ServiceWriter as ServiceWriter
from .config import (
    awards_ec_ror_id as awards_ec_ror_id,
    awards_openaire_funders_mapping as awards_openaire_funders_mapping,
)

class AwardsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

class OpenAIREProjectTransformer(BaseTransformer):
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

class CORDISProjectHTTPReader(BaseReader):
    def _iter(self, fp: Incomplete, *args: Any, **kwargs: Any) -> Any: ...
    def read(self, item: None = None, *args: Any, **kwargs: Any) -> Iterator[BytesIO]: ...

class CORDISProjectTransformer(BaseTransformer):
    pic_mapping_params: dict[str, Any]
    _pic_mapping_params: dict[str, Any]

    def __init__(
        self,
        *args: Any,
        pic_mapping: dict[str, str] | None = None,
        pic_mapping_params: dict[str, str | frozenset[str] | None] | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def pic_mapping(self) -> dict[str, str]: ...
    @staticmethod
    def _load_pic_mapping(source: str, *, filename: str, accepted_confidence: frozenset[str]) -> dict[str, str]: ...
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

class CORDISAwardsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[CORDISProjectHTTPReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[CORDISProjectTransformer | OpenAIREProjectTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[AwardsServiceWriter | CORDISAwardsServiceWriter]]
DATASTREAM_CONFIG_CORDIS: dict[str, list[dict[str, Any]]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
