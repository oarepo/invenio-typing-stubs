# Written by rpte-stubs. Put changes into stubs.toml, not here. a333f69ef8d17ec2
from collections.abc import Callable, Mapping, Sequence
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

type _JSON = dict[str, Any]

class MetadataComponent(ServiceComponent):
    field: str
    new_version_skip_fields: Sequence[str]
    new_version_generated_fields: Mapping[str, Callable[[RDMDraft | None, RDMRecord | None], str]]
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
