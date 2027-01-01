# Written by rpte-stubs. Put changes into stubs.toml, not here. bfa804d6f79859ff
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from invenio_communities.communities.resources.serializer import UICommunityJSONSerializer as UICommunityJSONSerializer
from invenio_communities.proxies import current_communities as current_communities
from invenio_pidstore.errors import PIDDeletedError as PIDDeletedError, PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_records_resources.services.errors import PermissionDenied as PermissionDenied, RecordPermissionDeniedError

from ..errors import CommunityDeletedError as CommunityDeletedError, LogoNotFoundError as LogoNotFoundError
from ..searchapp import search_app_context as search_app_context
from .communities import (
    communities_about as communities_about,
    communities_curation_policy as communities_curation_policy,
    communities_frontpage as communities_frontpage,
    communities_new as communities_new,
    communities_new_subcommunity as communities_new_subcommunity,
    communities_requests as communities_requests,
    communities_search as communities_search,
    communities_settings as communities_settings,
    communities_settings_collections as communities_settings_collections,
    communities_settings_pages as communities_settings_pages,
    communities_settings_privileges as communities_settings_privileges,
    communities_settings_submission_policy as communities_settings_submission_policy,
    communities_subcommunities as communities_subcommunities,
    community_theme_css_config as community_theme_css_config,
    invitations as invitations,
    members as members,
    membership_requests as membership_requests,
)
from .decorators import warn_deprecation as warn_deprecation

def not_found_error(error: PIDDoesNotExistError) -> tuple[str, int]: ...
def record_tombstone_error(error: CommunityDeletedError | PIDDeletedError) -> str | tuple[str, int]: ...
def record_permission_denied_error(error: RecordPermissionDeniedError) -> Response | tuple[str, int]: ...
def _can_create_community() -> bool: ...
def _show_create_community_link() -> bool: ...
def _has_about_page_content() -> bool: ...
def _has_curation_policy_page_content() -> bool: ...
def create_ui_blueprint(app: Flask) -> _Blueprint: ...
