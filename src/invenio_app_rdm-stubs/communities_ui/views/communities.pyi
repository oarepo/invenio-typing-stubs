# Written by rpte-stubs. Put changes into stubs.toml, not here. 0b17d857db0d1c64
from typing import Any

from flask.wrappers import Response
from invenio_communities.communities.services.results import CommunityItem

type _JSON = dict[str, Any]

def communities_detail(pid_value: str, community: CommunityItem, community_ui: _JSON) -> str: ...
def communities_home(pid_value: str, community: CommunityItem, community_ui: _JSON) -> Response: ...
def communities_browse(pid_value: str, community: CommunityItem, community_ui: _JSON) -> str: ...
def community_static_page(pid_value: str, community: CommunityItem, community_ui: _JSON, **kwargs: Any) -> str: ...
def community_collection(
    community: CommunityItem,
    community_ui: _JSON,
    pid_value: str,
    tree_slug: str | None = None,
    collection_slug: str | None = None,
) -> str: ...
