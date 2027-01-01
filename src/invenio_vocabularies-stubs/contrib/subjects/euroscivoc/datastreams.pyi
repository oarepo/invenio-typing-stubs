# Written by rpte-stubs. Put changes into stubs.toml, not here. ab586a6a48fafe57
from typing import Any

from invenio_vocabularies.datastreams.transformers import RDFTransformer as RDFTransformer
from rdflib.graph import Graph
from rdflib.term import URIRef

from ..config import euroscivoc_file_url as euroscivoc_file_url

class EuroSciVocSubjectsTransformer(RDFTransformer):
    def _get_notation(self, subject: URIRef, rdf_graph: Graph) -> str: ...
    def _get_parent_notation(self, broader: URIRef, rdf_graph: Graph) -> str: ...
    def _transform_entry(self, subject: URIRef, rdf_graph: Graph) -> dict[str, Any]: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[EuroSciVocSubjectsTransformer]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
