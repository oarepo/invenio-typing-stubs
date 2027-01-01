# Written by rpte-stubs. Put changes into stubs.toml, not here. 213209b2624e486b
from typing import Self, overload

from invenio_records.systemfields import SystemField as SystemField
from invenio_requests.records.api import Request

class RequestStatusField(SystemField):
    def __set__(self, record: Request, value: str) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[Request] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: Request, owner: type[Request] | None = ...) -> str | None: ...
