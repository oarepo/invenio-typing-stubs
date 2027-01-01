# Written by rpte-stubs. Put changes into stubs.toml, not here. d7137fcbe7d0251f
from typing import Self, overload

from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import gettext as _
from invenio_rdm_records.records.api import RDMDraft
from invenio_records.systemfields import SystemField as SystemField

from ...services.errors import RDMRecordsException as RDMRecordsException, ReviewStateError as ReviewStateError

class DraftStatus(SystemField):
    review_to_draft_statuses: dict[str, str]
    new_version_review_to_draft_statuses: dict[str, str]
    draft_cls: type[RDMDraft] | None

    def __init__(self, draft_cls: type[RDMDraft] | None = None, key: str | None = None) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[Draft | Record] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: Draft | Record, owner: type[Draft | Record] | None = ...) -> str: ...
