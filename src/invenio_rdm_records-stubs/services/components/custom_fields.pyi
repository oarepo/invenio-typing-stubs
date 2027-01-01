# Written by rpte-stubs. Put changes into stubs.toml, not here. 90842c10db7848c0
from collections.abc import Callable, Mapping, Sequence

from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.review.service import ReviewService
from invenio_rdm_records.services.services import RDMRecordService

from .metadata import MetadataComponent

class CustomFieldsComponent(MetadataComponent):
    field: str
    new_version_skip_fields: Sequence[str]
    new_version_generated_fields: Mapping[str, Callable[[RDMDraft | None, RDMRecord | None], str]]
    service: ReviewService | RDMRecordService
