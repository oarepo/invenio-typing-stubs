# Written by rpte-stubs. Put changes into stubs.toml, not here. 2e92ccff58132b70
from typing import Any

from celery import shared_task
from flask_principal import Identity as Identity, UserNeed as UserNeed
from invenio_access.permissions import (
    any_user as any_user,
    authenticated_user as authenticated_user,
    system_identity as system_identity,
    system_user_id as system_user_id,
)
from invenio_communities.generators import CommunityRoleNeed as CommunityRoleNeed
from invenio_communities.members.errors import AlreadyMemberError as AlreadyMemberError
from invenio_communities.proxies import current_communities as current_communities
from invenio_pidstore.errors import PersistentIdentifierError as PersistentIdentifierError
from invenio_records_resources.proxies import current_service_registry as current_service_registry
from invenio_records_resources.services.files.results import FileItem
from invenio_records_resources.services.files.service import FileService
from invenio_requests import (
    current_events_service as current_events_service,
    current_requests_service as current_requests_service,
)
from invenio_requests.customizations import CommentEventType as CommentEventType
from invenio_requests.services.requests.results import RequestItem
from invenio_vocabularies.records.api import Vocabulary as Vocabulary

from ..proxies import (
    current_oaipmh_server_service as current_oaipmh_server_service,
    current_rdm_records_service as current_rdm_records_service,
)
from ..requests import CommunitySubmission as CommunitySubmission
from ..services.errors import ReviewNotFoundError as ReviewNotFoundError
from .demo import create_fake_comment as create_fake_comment

def get_authenticated_identity(user_id: int) -> Identity: ...
@shared_task
def create_vocabulary_record(service_str: str, data: dict[str, Any]) -> None: ...
@shared_task
def create_demo_record(
    user_id: int | str, data: dict[str, dict[str, Any]], publish: bool = True, create_file: bool = False
) -> None: ...
def _add_file_to_draft(
    draft_file_service: FileService, draft_id: str, file_id: str, identity: Identity
) -> FileItem: ...
@shared_task
def create_demo_oaiset(user_id: int, data: dict[str, str]) -> None: ...
@shared_task
def create_demo_community(user_id: int, data: dict[str, Any]) -> None: ...
def _get_random_community(communities: list[dict[str, Any]]) -> tuple[str, int, Identity]: ...
def _add_comments_to_request(request: RequestItem, user_identity: Identity, comm_identity: Identity) -> None: ...
@shared_task
def create_demo_inclusion_requests(user_id: int, n_requests: int) -> None: ...
@shared_task
def create_demo_invitation_requests(user_id: int, n_requests: int) -> None: ...
