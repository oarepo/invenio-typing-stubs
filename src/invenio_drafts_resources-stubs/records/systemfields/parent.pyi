# Written by rpte-stubs. Put changes into stubs.toml, not here. 380512e002b5d56a
from typing import Any, overload

from invenio_db import db as db
from invenio_drafts_resources.records.api import Draft, ParentRecord, Record
from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import RelatedModelField as RelatedModelField
from invenio_records.systemfields.relatedmodelfield import RelatedModelFieldContext

class ParentField(RelatedModelField):
    _soft_delete: bool
    _hard_delete: bool

    def __init__(
        self,
        model: type[ParentRecord],
        key: str | None = None,
        create: bool = False,
        soft_delete: bool = True,
        hard_delete: bool = True,
    ) -> None: ...
    def create(self, record: Draft) -> ParentRecord: ...
    def delete(self, record: Draft, force: bool = False) -> None: ...
    def pre_create(self, record: Any) -> None: ...
    def post_delete(self, record: Any, force: bool = False) -> None: ...
    def pre_dump(self, record: Any, data: Any, dumper: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Any, data: Any, loader: SearchDumper | None = None) -> None: ...
    @staticmethod
    def load_parent(field: ParentField, record: Draft | Record) -> ParentRecord | None: ...
    @staticmethod
    def dump_parent(field: ParentField, record: Draft | Record, parent_record: ParentRecord) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> RelatedModelFieldContext: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> ParentRecord: ...  # type: ignore
