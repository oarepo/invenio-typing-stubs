# Written by rpte-stubs. Put changes into stubs.toml, not here. b61f0d29e1649630
from collections.abc import Callable
from typing import Any, Self, overload

from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField as SystemField
from invenio_records_resources.records.api import FileRecord, Record

from ....services.records.components.files import FilesAttrConfig as FilesAttrConfig
from ...dumpers import PartialFileDumper as PartialFileDumper
from .manager import FilesManager as FilesManager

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
    def pre_commit(self, record: Any) -> None: ...
    def post_create(self, record: Any) -> None: ...
    def post_dump(self, record: Any, data: Any, **kwargs: Any) -> None: ...
    def pre_load(self, data: Any, loader: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Any, data: Any, loader: SearchDumper | None = None) -> None: ...
    def post_delete(self, record: Any, force: bool = False) -> None: ...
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
