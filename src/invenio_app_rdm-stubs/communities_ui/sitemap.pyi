# Written by rpte-stubs. Put changes into stubs.toml, not here. e747a459dd3f8447
from collections.abc import Iterator
from typing import Any

from invenio_base import invenio_url_for as invenio_url_for
from invenio_communities.proxies import current_communities as current_communities
from invenio_search.api import RecordsSearchV2 as RecordsSearchV2
from invenio_sitemap import SitemapSection as SitemapSection, format_to_w3c as format_to_w3c

type _JSON = dict[str, Any]

class SitemapSectionOfCommunities(SitemapSection):
    def iter_entities(self) -> Iterator[dict[str, str]]: ...
    def to_dict(self, entity: dict[str, str]) -> _JSON: ...
