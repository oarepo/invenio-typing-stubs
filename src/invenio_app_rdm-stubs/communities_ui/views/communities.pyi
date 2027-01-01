# Written by rpte-stubs. Put changes into stubs.toml, not here. bde66ee902a92312
from typing import Any

from flask.wrappers import Response
from invenio_collections.errors import (
    CollectionNotFound as CollectionNotFound,
    CollectionTreeNotFound as CollectionTreeNotFound,
    LogoNotFoundError as LogoNotFoundError,
)
from invenio_communities.communities.services.results import CommunityItem
from invenio_communities.views.communities import (
    HEADER_PERMISSIONS as HEADER_PERMISSIONS,
    _get_roles_can_invite as _get_roles_can_invite,
    _get_roles_can_update as _get_roles_can_update,
    render_community_theme_template as render_community_theme_template,
)
from invenio_communities.views.decorators import pass_community as pass_community
from invenio_i18n import get_locale as get_locale
from invenio_pages.proxies import current_pages_service as current_pages_service
from invenio_pages.records.errors import PageNotFoundError as PageNotFoundError
from invenio_rdm_records.proxies import (
    current_community_collections_service as current_community_collections_service,
    current_community_records_service as current_community_records_service,
)
from invenio_rdm_records.resources.serializers import UIJSONSerializer as UIJSONSerializer
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError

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
