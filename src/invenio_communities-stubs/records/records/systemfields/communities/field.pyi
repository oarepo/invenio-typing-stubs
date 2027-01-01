# Written by rpte-stubs. Put changes into stubs.toml, not here. ca17d8daafa9b4e9
from typing import Any, overload

from flask_sqlalchemy.model import Model
from invenio_records.dictutils import filter_dict_keys as filter_dict_keys
from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField as SystemField
from invenio_records_resources.records.api import Record

from .context import CommunitiesFieldContext as CommunitiesFieldContext
from .manager import CommunitiesRelationManager as CommunitiesRelationManager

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
    def pre_commit(self, record: Any) -> None: ...
    def obj(self, record: Record) -> CommunitiesRelationManager: ...
    @overload
    def __get__(self, record: None, owner: type[Record] | None = ...) -> CommunitiesFieldContext: ...
    @overload
    def __get__(self, record: Record, owner: type[Record] | None = ...) -> CommunitiesRelationManager: ...
    def post_dump(self, record: Any, data: Any, dumper: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Any, data: Any, loader: SearchDumper | None = None) -> None: ...
