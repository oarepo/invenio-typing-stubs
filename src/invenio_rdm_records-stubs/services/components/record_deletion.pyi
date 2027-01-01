# Written by rpte-stubs. Put changes into stubs.toml, not here. 159a7c6cc48e5499
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

type _JSON = dict[str, Any]

class RecordDeletionComponent(ServiceComponent):
    service: ReviewService | RDMRecordService  # type: ignore

    def delete_record(
        self, identity: Identity, data: _JSON | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def update_tombstone(
        self, identity: Identity, data: _JSON | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def restore_record(
        self, identity: Identity, data: _JSON | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def mark_record(
        self, identity: Identity, data: _JSON | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
    def unmark_record(
        self, identity: Identity, data: _JSON | None = None, record: RDMRecord | None = None, **kwargs: Any
    ) -> None: ...
