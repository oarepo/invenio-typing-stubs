# Written by rpte-stubs. Put changes into stubs.toml, not here. 3ce468fbc7e61386
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_i18n.proxies import current_i18n as current_i18n
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

from ...records.systemfields.deletion_status import RecordDeletionStatusEnum as RecordDeletionStatusEnum
from ...resources.serializers.csl import (
    CSLJSONSerializer as CSLJSONSerializer,
    get_citation_string as get_citation_string,
    get_style_location as get_style_location,
)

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
