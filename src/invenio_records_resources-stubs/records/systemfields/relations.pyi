# Written by rpte-stubs. Put changes into stubs.toml, not here. 145c5d1ca0525b02
from typing import Any

from invenio_db import db as db
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier
from invenio_records.api import Record as _Record
from invenio_records.systemfields.relations import (
    InvalidRelationValue as InvalidRelationValue,
    ListRelation as ListRelation,
    NestedListRelation as NestedListRelation,
    RelationBase as RelationBase,
)
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields.pid import PIDFieldContext

class PIDRelation(RelationBase):
    pid_field: PIDFieldContext

    def __init__(self, *args: Any, pid_field: PIDFieldContext | None = None, **kwargs: Any) -> None: ...
    def resolve(self, id_: str) -> Record: ...
    def parse_value(self, value: _Record | PersistentIdentifier | str) -> str: ...

class PIDListRelation(ListRelation, PIDRelation): ...
class PIDNestedListRelation(NestedListRelation, PIDRelation): ...
