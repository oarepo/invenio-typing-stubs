# Written by rpte-stubs. Put changes into stubs.toml, not here. 34cdceef17c37578
from typing import Any, Self, overload

from invenio_drafts_resources.records.api import Draft, Record
from invenio_rdm_records.records.api import RDMDraft
from invenio_records.dictutils import dict_set as dict_set
from invenio_records.systemfields import SystemField as SystemField

class HasDraftCheckField(SystemField):
    draft_cls: type[RDMDraft] | None

    def __init__(self, draft_cls: type[RDMDraft] | None = None, key: str | None = None) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[Draft | Record] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: Draft | Record, owner: type[Draft | Record] | None = ...) -> bool: ...
    def pre_dump(self, record: Any, data: Any, **kwargs: Any) -> None: ...
    def post_load(self, record: Any, data: Any, **kwargs: Any) -> None: ...
