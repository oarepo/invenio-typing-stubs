# Written by rpte-stubs. Put changes into stubs.toml, not here. 9fa4721a36494e24
from typing import Any, overload

from flask_sqlalchemy.model import Model
from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField
from invenio_records_resources.records.api import Record

from .context import CommunitiesFieldContext
from .manager import CommunitiesRelationManager

class CommunitiesField(SystemField):
    _m2m_model_cls: type[Model]
    _context_cls: type[CommunitiesFieldContext]
    _manager_cls: type[CommunitiesRelationManager]

    def __init__(
        self,
        m2m_model_cls: type[Model],
        key: str = "communities",
        context_cls: type[CommunitiesFieldContext] | None = None,
        manager_cls: type[CommunitiesRelationManager] | None = None,
    ) -> None: ...
    def pre_commit(self, record: Record) -> None: ...
    def obj(self, record: Record) -> CommunitiesRelationManager: ...
    @overload
    def __get__(self, record: None, owner: type[Record] | None = ...) -> CommunitiesFieldContext: ...
    @overload
    def __get__(self, record: Record, owner: type[Record] | None = ...) -> CommunitiesRelationManager: ...
    def post_dump(self, record: Record, data: Any, dumper: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Record, data: Any, loader: SearchDumper | None = None) -> None: ...
