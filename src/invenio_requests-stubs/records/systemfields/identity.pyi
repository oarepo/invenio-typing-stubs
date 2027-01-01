# Written by rpte-stubs. Put changes into stubs.toml, not here. ac7558850a1bd2e5
from typing import Any, Self, overload

from invenio_records.systemfields import ModelField
from invenio_requests.records.api import Request

class IdentityField(ModelField):
    def assign(self, record: Request, **kwargs: Any) -> str: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> str | None: ...
