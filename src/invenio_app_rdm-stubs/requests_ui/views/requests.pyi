# Written by rpte-stubs. Put changes into stubs.toml, not here. 8b086cb87ea0c5dc
from typing import Any

from flask.wrappers import Response
from flask_login import login_required
from invenio_base import invenio_url_for as invenio_url_for
from invenio_checks.api import ChecksAPI as ChecksAPI
from invenio_communities.communities.services.results import CommunityItem
from invenio_communities.config import COMMUNITIES_ROLES as COMMUNITIES_ROLES
from invenio_communities.members.services.request import CommunityInvitation as CommunityInvitation
from invenio_communities.proxies import current_identities_cache as current_identities_cache
from invenio_communities.subcommunities.services.request import (
    SubCommunityInvitationRequest as SubCommunityInvitationRequest,
    SubCommunityRequest as SubCommunityRequest,
)
from invenio_communities.utils import identity_cache_key as identity_cache_key
from invenio_communities.views.communities import (
    MEMBERS_PERMISSIONS as MEMBERS_PERMISSIONS,
    render_community_theme_template as render_community_theme_template,
)
from invenio_communities.views.decorators import pass_community as pass_community
from invenio_i18n.ext import current_i18n as current_i18n
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_rdm_records.requests import (
    CommunityInclusion as CommunityInclusion,
    CommunitySubmission as CommunitySubmission,
)
from invenio_rdm_records.resources.serializers import UIJSONSerializer as UIJSONSerializer
from invenio_rdm_records.services.errors import RecordDeletedException as RecordDeletedException
from invenio_rdm_records.services.files.service import RDMFileService
from invenio_rdm_records.services.generators import CommunityInclusionNeed as CommunityInclusionNeed
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_requests.customizations import AcceptAction as AcceptAction
from invenio_requests.resolvers.registry import ResolverRegistry as ResolverRegistry
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.views.decorators import pass_request as pass_request
from invenio_users_resources.proxies import current_user_resources as current_user_resources
from invenio_vocabularies.proxies import current_service as vocabulary_service
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict

from ...records_ui.utils import get_external_resources as get_external_resources
from ...records_ui.views.decorators import (
    draft_files_service as draft_files_service,
    draft_media_files_service as draft_media_files_service,
    files_service as files_service,
    media_files_service as media_files_service,
)
from ...records_ui.views.deposits import (
    get_user_communities_memberships as get_user_communities_memberships,
    load_custom_fields as load_custom_fields,
)

type _JSON = dict[str, Any]

def _resolve_topic_record(request: RequestItem) -> dict[str, Any]: ...
def _list_files(service: RDMFileService, record_pid: str) -> dict[str, Any]: ...
def _resolve_record_or_draft_files(record: dict[str, Any] | None, request: RequestItem) -> dict[str, Any] | None: ...
def _resolve_record_or_draft_media_files(
    record: dict[str, Any] | None, request: RequestItem
) -> dict[str, Any] | None: ...
@login_required
def user_dashboard_request_view(request: RequestItem, **kwargs: Any) -> str: ...
@login_required
def community_dashboard_request_view(
    request: RequestItem, community: CommunityItem, community_ui: _JSON, **kwargs: Any
) -> str: ...
@login_required
def community_dashboard_invitation_view(
    request: RequestItem, community: CommunityItem, community_ui: _JSON, **kwargs: Any
) -> str: ...
@login_required
def community_dashboard_membership_request_view(
    request: RequestItem, community: CommunityItem, community_ui: _JSON, **kwargs: Any
) -> str: ...
@login_required
def rerun_check_view(check_run_id: str) -> Response: ...
def is_accepted_request(request_dict: dict[str, Any]) -> bool: ...
