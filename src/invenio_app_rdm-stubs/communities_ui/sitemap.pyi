# Written by rpte-stubs. Put changes into stubs.toml, not here. 31739801905db39d
from collections.abc import Generator
from typing import Any

from invenio_sitemap import SitemapSection

type _JSON = dict[str, Any]

class SitemapSectionOfCommunities(SitemapSection):
    def iter_entities(self) -> Generator[dict[str, str], None, None]: ...
    def to_dict(self, entity: dict[str, str]) -> _JSON: ...
