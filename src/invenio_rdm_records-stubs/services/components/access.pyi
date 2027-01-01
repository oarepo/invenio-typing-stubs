# Written by rpte-stubs. Put changes into stubs.toml, not here. 99effa68f383f23c
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_i18n import gettext as _
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

type _JSON = dict[str, Any]

class AccessComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def _populate_access_and_validate(
        self, identity: Identity, data: _JSON, record: RDMDraft, **kwargs: Any
    ) -> None: ...
    def _init_owner(self, identity: Identity, record: RDMDraft, **kwargs: Any) -> None: ...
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
