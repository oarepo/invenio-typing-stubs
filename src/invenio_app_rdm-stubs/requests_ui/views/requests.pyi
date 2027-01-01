# Written by rpte-stubs. Put changes into stubs.toml, not here. 021cda817994ded7
from typing import Any

from flask.wrappers import Response
from flask_login import login_required
from invenio_communities.communities.services.results import CommunityItem
from invenio_rdm_records.services.files.service import RDMFileService
from invenio_requests.services.requests.results import RequestItem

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
