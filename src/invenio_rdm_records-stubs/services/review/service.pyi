# Written by rpte-stubs. Put changes into stubs.toml, not here. 6cea4ae536eb60ff
from typing import Any

from flask_principal import Identity
from invenio_communities import current_communities as current_communities
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records import RecordService as RecordService
from invenio_drafts_resources.services.records.uow import ParentRecordCommitOp as ParentRecordCommitOp
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_rdm_records.records.api import RDMDraft
from invenio_rdm_records.requests.community_submission import CommunitySubmission
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_records_resources.services.uow import (
    RecordCommitOp as RecordCommitOp,
    RecordIndexOp as RecordIndexOp,
    unit_of_work as unit_of_work,
)
from invenio_requests import (
    current_request_type_registry as current_request_type_registry,
    current_requests_service as current_requests_service,
)
from invenio_requests.resolvers.registry import ResolverRegistry as ResolverRegistry
from invenio_requests.services.requests.results import RequestItem

from ...notifications.builders import (
    CommunityInclusionSubmittedNotificationBuilder as CommunityInclusionSubmittedNotificationBuilder,
)
from ...proxies import current_rdm_records as current_rdm_records
from ...requests.decorators import request_next_link as request_next_link
from ..errors import (
    RecordSubmissionClosedCommunityError as RecordSubmissionClosedCommunityError,
    ReviewExistsError as ReviewExistsError,
    ReviewNotFoundError as ReviewNotFoundError,
    ReviewStateError as ReviewStateError,
)

type _JSON = dict[str, Any]

class ReviewService(RecordService):
    config: RDMRecordServiceConfig  # type: ignore

    @property
    def supported_types(self) -> list[str]: ...
    def _validate_request_type(self, request_type: str) -> CommunitySubmission: ...
    def create(
        self,
        identity: Identity,
        data: _JSON,
        record: RDMDraft,
        uow: UnitOfWork | None = None,
        allow_new_record_version_review: bool = False,
    ) -> RequestItem: ...
    def read(self, identity: Identity, id_: str) -> RequestItem: ...
    def update(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        allow_new_record_version_review: bool = False,
    ) -> RequestItem: ...
    def delete(
        self, identity: Identity, id_: str, revision_id: int | None = None, uow: UnitOfWork | None = None
    ) -> bool: ...
    def submit(
        self,
        identity: Identity,
        id_: str,
        data: _JSON | None = None,
        require_review: bool = False,
        uow: UnitOfWork | None = None,
    ) -> RequestItem: ...
