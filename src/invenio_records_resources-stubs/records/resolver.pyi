# Written by rpte-stubs. Put changes into stubs.toml, not here. e7e500ca8e8a7d6e
from collections.abc import Callable
from typing import Any
from uuid import UUID

from invenio_db import db as db
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier, PIDStatus as PIDStatus
from invenio_records.api import Record
from invenio_records_resources.records.api import PersistentIdentifierWrapper, Record as _Record

class UUIDResolver(object):
    object_getter: Callable[[UUID], Record] | None

    def __init__(self, getter: Callable[[UUID], Record] | None = None, **kwargs: Any) -> None: ...
    def resolve(self, pid_value: str | UUID) -> tuple[PersistentIdentifier, Record]: ...

class ModelResolver(object):
    _record_cls: type[_Record]
    model_field_name: str

    def __init__(self, record_cls: type[_Record], model_field_name: str, **kwargs: Any) -> None: ...
    def resolve(self, pid_value: str) -> tuple[PersistentIdentifierWrapper, _Record]: ...
