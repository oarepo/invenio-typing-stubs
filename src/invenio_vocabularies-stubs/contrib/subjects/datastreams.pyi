# Written by rpte-stubs. Put changes into stubs.toml, not here. 89b5d10558b72a99
from typing import Any

from invenio_vocabularies.contrib.subjects.euroscivoc.datastreams import EuroSciVocSubjectsTransformer
from invenio_vocabularies.contrib.subjects.gemet.datastreams import GEMETSubjectsTransformer
from invenio_vocabularies.contrib.subjects.mesh.datastreams import MeshSubjectsTransformer
from invenio_vocabularies.contrib.subjects.nvs.datastreams import NVSSubjectsTransformer
from invenio_vocabularies.datastreams.readers import BaseReader

from ...datastreams.writers import ServiceWriter

class SubjectsServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, str]) -> str: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[BaseReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[
    str,
    type[EuroSciVocSubjectsTransformer | GEMETSubjectsTransformer | MeshSubjectsTransformer | NVSSubjectsTransformer],
]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[SubjectsServiceWriter]]
DATASTREAM_CONFIG: dict[str, list[dict[str, str]]]
