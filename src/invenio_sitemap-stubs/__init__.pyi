# Written by rpte-stubs. Put changes into stubs.toml, not here. 4be1bf4a8c4dbb96
from .cache import SitemapCache, SitemapIndexCache
from .ext import InvenioSitemap
from .sitemap import SitemapSection
from .utils import format_to_w3c, iterate_urls_of_sitemap_indices

__version__: str

__all__ = (
    "__version__",
    "InvenioSitemap",
    "SitemapCache",
    "SitemapIndexCache",
    "SitemapSection",
    "format_to_w3c",
    "iterate_urls_of_sitemap_indices",
)
