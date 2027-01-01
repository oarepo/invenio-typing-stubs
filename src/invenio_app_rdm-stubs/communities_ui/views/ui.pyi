# Written by rpte-stubs. Put changes into stubs.toml, not here. ccb4b4ba5cae2e10
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from invenio_app_rdm.views import create_url_rule as create_url_rule
from invenio_collections.searchapp import search_app_context as c_search_app_context
from invenio_communities.errors import CommunityDeletedError as CommunityDeletedError
from invenio_communities.views.ui import (
    not_found_error as not_found_error,
    record_permission_denied_error as record_permission_denied_error,
    record_tombstone_error as record_tombstone_error,
)
from invenio_pidstore.errors import PIDDeletedError as PIDDeletedError, PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.proxies import current_community_collections_service as current_community_collections_service
from invenio_records_resources.services.errors import (
    PermissionDeniedError as PermissionDeniedError,
    RecordPermissionDeniedError as RecordPermissionDeniedError,
)

from ..searchapp import search_app_context as search_app_context
from .communities import (
    communities_browse as communities_browse,
    communities_detail as communities_detail,
    communities_home as communities_home,
    community_collection as community_collection,
    community_static_page as community_static_page,
)

def _show_browse_page() -> bool: ...
def create_ui_blueprint(app: Flask) -> _Blueprint: ...
