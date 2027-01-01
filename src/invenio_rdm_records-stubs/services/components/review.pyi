# Written by rpte-stubs. Put changes into stubs.toml, not here. df83f63e70065f13
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.policy import NewRecordVersionReviewPolicy as NewRecordVersionReviewPolicy
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService
from invenio_requests import current_requests_service as current_requests_service

from ...proxies import current_rdm_records_service as current_rdm_records_service
from ...requests.community_submission import CommunitySubmission as CommunitySubmission
from ..errors import ReviewExistsError as ReviewExistsError, ReviewStateError as ReviewStateError

type _JSON = dict[str, Any]

class ReviewComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: RDMDraft | None = None, **kwargs: Any
    ) -> None: ...
    def delete_draft(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, force: bool = False
    ) -> None: ...
    def publish(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def new_version(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None
    ) -> None: ...
