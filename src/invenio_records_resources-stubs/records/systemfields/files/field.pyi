# Written by rpte-stubs. Put changes into stubs.toml, not here. e5fb22f115e925d6
from collections.abc import Callable
from typing import Any, Self, overload

from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField
from invenio_records_resources.records.api import FileRecord, Record

from .manager import FilesManager

class FilesField(SystemField):
    _dump_entries: bool | Callable[[Record], bool]
    _enabled: bool
    _bucket_id_attr: str
    _bucket_attr: str
    _bucket_args: Callable[[Record], dict[str, Any]] | dict[str, Any]
    _create: bool
    _delete: bool

    def __init__(
        self,
        key: str = ...,
        bucket_id_attr: str = ...,
        bucket_attr: str = ...,
        store: bool = True,
        dump: bool = False,
        dump_entries: bool | Callable[[Record], bool] = True,
        file_cls: type[FileRecord] | None = None,
        enabled: bool = True,
        bucket_args: Callable[[Record], dict[str, Any]] | None = None,
        create: bool = True,
        delete: bool = True,
    ) -> None: ...
    @property
    def file_cls(self) -> type[FileRecord]: ...
    def pre_commit(self, record: Record) -> None: ...
    def post_create(self, record: Record) -> None: ...
    def post_dump(self, record: Record, data: Any, **kwargs: Any) -> None: ...
    def pre_load(self, data: Any, loader: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Record, data: Any, loader: SearchDumper | None = None) -> None: ...
    def post_delete(self, record: Record, force: bool = False) -> None: ...
    @property
    def _manager_options(self) -> dict[str, Any]: ...
    def obj(self, record: Record) -> FilesManager | None: ...
    def load(self, record: Record, data: dict[str, Any], from_dump: bool = False) -> FilesManager: ...
    def dump(self, record: Record, files: FilesManager, include_entries: bool = False) -> dict[str, Any]: ...
    def store(self, record: Record, files: FilesManager) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> FilesManager: ...
