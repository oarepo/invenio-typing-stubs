# Written by rpte-stubs. Put changes into stubs.toml, not here. 306acd55d81d4e40
from collections.abc import Generator
from io import BytesIO
from typing import Any, NoReturn

from _typeshed import Incomplete
from invenio_vocabularies.datastreams.datastreams import StreamEntry

from ...datastreams.readers import BaseReader
from ...datastreams.transformers import BaseTransformer
from ...datastreams.writers import ServiceWriter

class AwardsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

class OpenAIREProjectTransformer(BaseTransformer):
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...

class CORDISProjectHTTPReader(BaseReader):
    def _iter(self, fp: Incomplete, *args: Any, **kwargs: Any) -> NoReturn: ...
    def read(self, item: None = None, *args: Any, **kwargs: Any) -> Generator[BytesIO, None, None]: ...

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
