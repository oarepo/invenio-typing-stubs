# Written by rpte-stubs. Put changes into stubs.toml, not here. ddb19131231e245d
from typing import Self, overload

from invenio_access.permissions import system_user_id as system_user_id
from invenio_rdm_records.records.api import RDMParent
from invenio_records_resources.records.systemfields.calculated import CalculatedField as CalculatedField

class IsVerifiedField(CalculatedField):
    def __init__(self, key: str | None = None) -> None: ...
    def calculate(self, record: RDMParent) -> bool: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> bool: ...
