# Written by rpte-stubs. Put changes into stubs.toml, not here. 1920d38257c0c257
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import DraftFilesComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

type _JSON = dict[str, Any]

class RDMDraftFilesComponent(DraftFilesComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: RDMDraft | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
    def publish(
        self,
        identity: Identity,
        draft: RDMDraft | None = None,
        record: RDMRecord | None = None,
        errors: list[dict[str, Any]] | None = None,
    ) -> None: ...
