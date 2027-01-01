# Written by rpte-stubs. Put changes into stubs.toml, not here. 076d99a7a417f035
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records import RecordService
from invenio_rdm_records.records.api import RDMDraft
from invenio_rdm_records.requests.community_submission import CommunitySubmission
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_requests.services.requests.results import RequestItem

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
