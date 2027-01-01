# Written by rpte-stubs. Put changes into stubs.toml, not here. b9dc23d3bdcdc9f5
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.config import SearchOptions
from invenio_records_resources.services.records.facets.facets import DateFacet, TermsFacet
from invenio_search.api import RecordsSearchV2
from opensearch_dsl.query import Bool, Term, Terms

from .base import ParamInterpreter

type _JSON = dict[str, Any]

class FacetsParam(ParamInterpreter):
    selected_values: dict[str, list[str]]
    _filters: dict[str, Term | Terms]

    def __init__(self, config: type[SearchOptions]) -> None: ...
    @property
    def facets(self) -> dict[str, DateFacet | TermsFacet]: ...
    def add_filter(self, name: str, values: list[str]) -> None: ...
    @staticmethod
    def _combine(filters: list[Term | Terms]) -> Bool | Term | Terms | None: ...
    def filter(self, search: RecordsSearchV2) -> RecordsSearchV2: ...
    def aggregate(self, search: RecordsSearchV2) -> RecordsSearchV2: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
