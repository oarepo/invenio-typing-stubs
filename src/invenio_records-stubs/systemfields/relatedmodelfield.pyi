# Written by rpte-stubs. Put changes into stubs.toml, not here. 55ef8174547ba15b
from collections.abc import Callable
from typing import Any, overload

from flask_sqlalchemy.model import Model
from invenio_db import db as db
from invenio_records.api import Record

from .base import SystemField as SystemField, SystemFieldContext as SystemFieldContext

class RelatedModelFieldContext(SystemFieldContext):
    def session_merge(self, record: Record) -> None: ...

class RelatedModelField(SystemField):
    _model: type[Model | Record]
    _required: bool
    _load: Callable[[RelatedModelField, Record], Model | Record | None]
    _dump: Callable[[RelatedModelField, Record, Model | Record], None]
    _context_cls: type[RelatedModelFieldContext]

    def __init__(
        self,
        model: type[Model | Record],
        key: str | None = None,
        required: bool = False,
        load: Callable[[RelatedModelField, Record], Model | Record | None] | None = None,
        dump: Callable[[RelatedModelField, Record, Model | Record], None] | None = None,
        context_cls: type[RelatedModelFieldContext] | None = None,
    ) -> None: ...
    def pre_commit(self, record: Any) -> None: ...
    def obj(self, record: Record) -> Model | Record | None: ...
    def set_obj(self, record: Record, obj: Model | Record) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[Record] | None = ...) -> RelatedModelFieldContext: ...
    @overload
    def __get__(self, record: Record, owner: type[Record] | None = ...) -> Model | None: ...
    def __set__(self, record: Record, pid: Model | Record) -> None: ...
