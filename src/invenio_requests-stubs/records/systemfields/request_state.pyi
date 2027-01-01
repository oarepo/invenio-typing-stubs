# Written by rpte-stubs. Put changes into stubs.toml, not here. 2aff18a9ea8c0e49
from typing import Self, overload

from invenio_records_resources.records.systemfields.calculated import CalculatedField
from invenio_requests.records.api import Request

from ...customizations import RequestState

class RequestStateCalculatedField(CalculatedField):
    _expected_state: RequestState

    def __init__(self, key: str | None = None, expected_state: RequestState = ...) -> None: ...
    def calculate(self, record: Request) -> bool: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> bool: ...
