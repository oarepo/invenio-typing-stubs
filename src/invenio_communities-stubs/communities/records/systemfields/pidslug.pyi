# Written by rpte-stubs. Put changes into stubs.toml, not here. 5869f36896fe8b87
from typing import Any, overload
from uuid import UUID

from invenio_communities.communities.records.api import Community
from invenio_db import db as db
from invenio_pidstore.errors import PIDDeletedError as PIDDeletedError, PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records.systemfields import SystemField as SystemField, SystemFieldContext as SystemFieldContext
from invenio_records_resources.records.api import PersistentIdentifierWrapper as PersistentIdentifierWrapper

class PIDSlugFieldContext(SystemFieldContext):
    def parse_pid(self, value: str | UUID) -> str | UUID: ...
    def resolve(self, pid_value: str | UUID, registered_only: bool = True) -> Community: ...

class PIDSlugField(SystemField):
    _id_field: str
    _slug_field: str

    def __init__(self, id_field: str, slug_field: str) -> None: ...
    def obj(self, record: Community) -> PersistentIdentifierWrapper: ...
    @overload
    def __get__(self, record: None, owner: type[Community] | None = ...) -> PIDSlugFieldContext: ...
    @overload
    def __get__(self, record: Community, owner: type[Community] | None = ...) -> PersistentIdentifierWrapper: ...
    def pre_commit(self, record: Any) -> None: ...
