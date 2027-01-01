# Written by rpte-stubs. Put changes into stubs.toml, not here. 17e2c5ef1bc56ffe
from collections.abc import Iterator
from datetime import datetime

from invenio_base import invenio_url_for as invenio_url_for
from invenio_cache import current_cache as current_cache

from .cache import SitemapIndexCache as SitemapIndexCache

def format_to_w3c(dt: datetime | str) -> str: ...
def parse_from_w3c(dt_w3c_str: str) -> datetime: ...
def iterate_urls_of_sitemap_indices() -> Iterator[str]: ...
