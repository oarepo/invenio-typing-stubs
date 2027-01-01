# Written by rpte-stubs. Put changes into stubs.toml, not here. aec5127e2c4d3123
from typing import Any

from invenio_vocabularies.datastreams.transformers import RDFTransformer
from rdflib.graph import Graph
from rdflib.term import Literal, URIRef

class NVSSubjectsTransformer(RDFTransformer):
    def _get_subject_data(self, rdf_graph: Graph, subject: URIRef) -> dict[str, list[Literal | URIRef]]: ...
    def _transform_entry(self, subject: URIRef, rdf_graph: Graph) -> dict[str, Any]: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[NVSSubjectsTransformer]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
