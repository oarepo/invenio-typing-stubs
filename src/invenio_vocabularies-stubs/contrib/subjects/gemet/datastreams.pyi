# Written by rpte-stubs. Put changes into stubs.toml, not here. c85f93eaa082b125
from typing import Any

from invenio_vocabularies.datastreams.transformers import RDFTransformer as RDFTransformer
from rdflib.graph import Graph
from rdflib.term import URIRef

from ..config import gemet_file_url as gemet_file_url

class GEMETSubjectsTransformer(RDFTransformer):
    def _get_parent_notation(self, broader: URIRef, rdf_graph: Graph) -> str: ...
    def _get_groups_and_themes(self, subject: URIRef, rdf_graph: Graph) -> tuple[list[str], list[str]]: ...
    def _transform_entry(self, subject: URIRef, rdf_graph: Graph) -> dict[str, Any]: ...

VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[GEMETSubjectsTransformer]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
