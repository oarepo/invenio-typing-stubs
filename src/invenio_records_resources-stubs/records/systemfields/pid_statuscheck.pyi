# Written by rpte-stubs. Put changes into stubs.toml, not here. a9370d5724e98274
from typing import Any, Self, overload

from invenio_pidstore.models import PIDStatus
from invenio_records.systemfields import SystemField
from invenio_records_resources.records.api import Record

class PIDStatusCheckField(SystemField):
    _pid_status: list[PIDStatus]
    _dump: bool

    def __init__(self, key: str = "pid", status: PIDStatus | None = None, dump: bool = False) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> bool: ...
    def pre_dump(self, record: Record, data: Any, **kwargs: Any) -> None: ...
    def pre_load(self, data: Any, **kwargs: Any) -> None: ...
