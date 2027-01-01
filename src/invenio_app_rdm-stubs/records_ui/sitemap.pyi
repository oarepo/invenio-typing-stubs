# Written by rpte-stubs. Put changes into stubs.toml, not here. 4701abdb3f56b0e6
from collections.abc import Iterator
from typing import Any

from invenio_base import invenio_url_for as invenio_url_for
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_search.api import RecordsSearchV2 as RecordsSearchV2
from invenio_sitemap import SitemapSection as SitemapSection, format_to_w3c as format_to_w3c
from opensearch_dsl.response.hit import Hit

type _JSON = dict[str, Any]

class SitemapSectionOfRDMRecords(SitemapSection):
    def iter_entities(self) -> Iterator[Hit]: ...
    def to_dict(self, entity: Hit) -> _JSON: ...
