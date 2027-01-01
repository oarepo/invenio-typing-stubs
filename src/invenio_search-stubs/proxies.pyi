# Written by rpte-stubs. Put changes into stubs.toml, not here. bd826838f93decab
from invenio_search.ext import _SearchState
from opensearchpy.client import OpenSearch

def _get_current_search() -> _SearchState: ...
def _get_current_search_client() -> OpenSearch: ...

current_search: _SearchState
current_search_client: OpenSearch
