# Written by rpte-stubs. Put changes into stubs.toml, not here. a7ddd368b6d159e0
from collections.abc import Generator
from typing import Any

from invenio_sitemap import SitemapSection
from opensearch_dsl.response.hit import Hit

type _JSON = dict[str, Any]

class SitemapSectionOfRDMRecords(SitemapSection):
    def iter_entities(self) -> Generator[Hit, None, None]: ...
    def to_dict(self, entity: Hit) -> _JSON: ...
