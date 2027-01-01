# Written by rpte-stubs. Put changes into stubs.toml, not here. c91e608d458fe508
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from invenio_cache import current_cache as current_cache

from .cache import SitemapCache as SitemapCache, SitemapIndexCache as SitemapIndexCache

blueprint: _Blueprint

def _get_cached_or_404(cache_cls: type[SitemapIndexCache], page: int) -> tuple[dict[str, str]]: ...
def xml_response(body: str) -> Response: ...
@blueprint.route("/sitemap.xml", methods=["GET"])
def sitemap_root() -> Response: ...
@blueprint.route("/sitemap_index_<int:page>.xml", methods=["GET"])
def sitemap_index(page: int) -> Response: ...
@blueprint.route("/sitemap_<int:page>.xml", methods=["GET"])
def sitemap(page: int) -> Response: ...
