# Written by rpte-stubs. Put changes into stubs.toml, not here. b07d2645e3beb058
from typing import Any

from invenio_vocabularies.datastreams.datastreams import StreamEntry
from invenio_vocabularies.datastreams.readers import BaseReader
from invenio_vocabularies.datastreams.transformers import (
    BaseTransformer as BaseTransformer,
    TransformerError as TransformerError,
)
from invenio_vocabularies.datastreams.writers import BaseWriter

class MeshSubjectsTransformer(BaseTransformer):
    def apply(self, stream_entry: StreamEntry, *args: Any, **kwargs: Any) -> StreamEntry: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[BaseReader]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[BaseWriter]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[MeshSubjectsTransformer]]
