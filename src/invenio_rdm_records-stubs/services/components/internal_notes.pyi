# Written by rpte-stubs. Put changes into stubs.toml, not here. 106db8b76875e5a2
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

type _JSON = dict[str, Any]

class InternalNotesComponent(ServiceComponent):
    field: str
    service: ReviewService | RDMRecordService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: RDMDraft | None = None, **kwargs: Any
    ) -> None: ...
    def update_draft(
        self, identity: Identity, data: _JSON | None = None, record: RDMDraft | None = None, **kwargs: Any
    ) -> None: ...
    def publish(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def edit(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def new_version(
        self, identity: Identity, draft: RDMDraft | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
