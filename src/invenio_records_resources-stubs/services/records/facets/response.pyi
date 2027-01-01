# Written by rpte-stubs. Put changes into stubs.toml, not here. f876cb86735733d7
from collections.abc import Generator

from invenio_records_resources.services.records.facets.facets import DateFacet, TermsFacet
from invenio_records_resources.services.records.params.facets import FacetsParam
from invenio_search.engine import dsl
from opensearch_dsl.response.aggs import FieldBucketData
from opensearch_dsl.utils import AttrDict

class FacetsResponse(dsl.response.Response):
    @classmethod
    def create_response_cls(cls, facets_param: FacetsParam) -> type[FacetsResponse]: ...
    def _iter_facets(self) -> Generator[tuple[str, DateFacet | TermsFacet, FieldBucketData, list[str]], None, None]: ...
    @property
    def facets(self) -> AttrDict: ...
    @property
    def labelled_facets(self) -> AttrDict: ...
