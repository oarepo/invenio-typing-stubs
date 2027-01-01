# Written by rpte-stubs. Put changes into stubs.toml, not here. 50911367d87fc3a7
from enum import Enum
from typing import Any, Self, overload

from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField

from ..embargo import Embargo
from ..protection import Protection

class AccessStatusEnum(Enum):
    OPEN = "open"
    EMBARGOED = "embargoed"
    RESTRICTED = "restricted"
    METADATA_ONLY = "metadata-only"

class RecordAccess:
    protection_cls: type[Protection]
    embargo_cls: type[Embargo]
    protection: Any
    embargo: Embargo
    has_files: bool | None
    errors: list[Exception]

    def __init__(
        self,
        protection: Protection | None = None,
        embargo: Embargo | None = None,
        protection_cls: type[Protection] | None = None,
        embargo_cls: type[Embargo] | None = None,
        has_files: bool | None = None,
    ) -> None: ...
    @property
    def status(self) -> AccessStatusEnum: ...
    def dump(self) -> dict[str, Any]: ...
    def lift_embargo(self) -> bool: ...
    def refresh_from_dict(self, access_dict: dict[str, Any]) -> None: ...
    @classmethod
    def from_dict(
        cls,
        access_dict: dict[str, Any],
        protection_cls: type[Protection] | None = None,
        embargo_cls: type[Embargo] | None = None,
        has_files: bool | None = None,
    ) -> RecordAccess: ...
    def __eq__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...

class RecordAccessField(SystemField):
    _access_obj_class: type[RecordAccess]

    def __init__(self, key: str = "access", access_obj_class: type[RecordAccess] = ...) -> None: ...
    def obj(self, instance: RDMDraft | RDMRecord) -> RecordAccess: ...
    def set_obj(self, record: RDMDraft | RDMRecord, obj: RecordAccess) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> RecordAccess: ...
    def __set__(self, record: RDMDraft | RDMRecord, obj: RecordAccess) -> None: ...
    def pre_commit(self, record: RDMDraft | RDMRecord) -> None: ...
    def post_dump(self, record: RDMDraft | RDMRecord, data: Any, dumper: SearchDumper | None = None) -> None: ...
    def pre_load(self, data: Any, loader: SearchDumper | None = None) -> None: ...
