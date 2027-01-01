# Written by rpte-stubs. Put changes into stubs.toml, not here. 5867113d4370a700
from typing import Any

from invenio_vocabularies.datastreams.errors import TransformerError as TransformerError
from invenio_vocabularies.datastreams.readers import RDFReader as RDFReader
from invenio_vocabularies.datastreams.transformers import RDFTransformer as RDFTransformer
from rdflib.graph import Graph
from rdflib.term import Literal, URIRef

from ..config import nvs_file_url as nvs_file_url

class NVSSubjectsTransformer(RDFTransformer):
    def _get_subject_data(self, rdf_graph: Graph, subject: URIRef) -> dict[str, list[Literal | URIRef]]: ...
    def _transform_entry(self, subject: URIRef, rdf_graph: Graph) -> dict[str, Any]: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[NVSSubjectsTransformer]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
