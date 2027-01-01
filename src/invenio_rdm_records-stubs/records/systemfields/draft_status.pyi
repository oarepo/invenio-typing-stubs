# Written by rpte-stubs. Put changes into stubs.toml, not here. 6025bb0c2c8a0b8c
from typing import Self, overload

from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records.systemfields import SystemField

class DraftStatus(SystemField):
    review_to_draft_statuses: dict[str, str]
    new_version_review_to_draft_statuses: dict[str, str]
    draft_cls: type[RDMDraft] | None

    def __init__(self, draft_cls: type[RDMDraft] | None = None, key: str | None = None) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[RDMDraft | RDMRecord] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: RDMDraft | RDMRecord, owner: type[RDMDraft | RDMRecord] | None = ...) -> str: ...
