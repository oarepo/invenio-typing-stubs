# Written by rpte-stubs. Put changes into stubs.toml, not here. 35bdcc00adc71afe
from collections.abc import Iterator

from invenio_records_resources.services.records.facets.facets import DateFacet, TermsFacet
from invenio_records_resources.services.records.params.facets import FacetsParam
from invenio_search.engine import dsl as dsl
from opensearch_dsl.response.aggs import FieldBucketData
from opensearch_dsl.utils import AttrDict

class FacetsResponse(dsl.response.Response):
    @classmethod
    def create_response_cls(cls, facets_param: FacetsParam) -> type[FacetsResponse]: ...
    def _iter_facets(self) -> Iterator[tuple[str, DateFacet | TermsFacet, FieldBucketData, list[str]]]: ...
    @property
    def facets(self) -> AttrDict: ...
    @property
    def labelled_facets(self) -> AttrDict: ...
