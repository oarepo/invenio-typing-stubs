# Written by rpte-stubs. Put changes into stubs.toml, not here. 51074d8b0e1fdf53
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record as _Record
from invenio_records.systemfields.relations import ListRelation, NestedListRelation, RelationBase
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields.pid import PIDFieldContext

class PIDRelation(RelationBase):
    pid_field: PIDFieldContext

    def __init__(self, *args: Any, pid_field: PIDFieldContext | None = None, **kwargs: Any) -> None: ...
    def resolve(self, id_: str) -> Record: ...
    def parse_value(self, value: _Record | PersistentIdentifier | str) -> str: ...

class PIDListRelation(ListRelation, PIDRelation): ...
class PIDNestedListRelation(NestedListRelation, PIDRelation): ...
