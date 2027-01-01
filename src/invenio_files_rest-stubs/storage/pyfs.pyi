# Written by rpte-stubs. Put changes into stubs.toml, not here. fa6f6f034d8cd83b
from _io import BufferedRandom, BufferedReader, BufferedWriter, _IOBase
from collections.abc import Callable, Iterator
from datetime import datetime
from pathlib import Path

from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.models import FileInstance
from werkzeug.wsgi import LimitedStream

from ..helpers import make_path as make_path
from .base import FileStorage as FileStorage

class FS:
    _root_directory: Path
    _writeable: bool

    def __init__(self, base_directory: str, writeable: bool = True, create: bool = True) -> None: ...
    def open(self, path: str, mode: str = "rb") -> BufferedRandom | BufferedReader | BufferedWriter: ...
    def exists(self, path: str) -> bool: ...
    def remove(self, path: str) -> None: ...
    def removedir(self, path: str) -> None: ...
    def walk(self, path: str) -> Iterator[tuple[str, list[str], list[str]]]: ...
    def _get_full_path(self, path: str) -> Path: ...
    @classmethod
    def _get_path_from_uri(cls, uri_or_path: str) -> Path: ...
    @classmethod
    def dirname(cls, uri_or_path: str) -> str: ...
    @classmethod
    def basename(cls, uri_or_path: str) -> str: ...
    @classmethod
    def split_path(cls, uri_or_path: str) -> tuple[str, str]: ...

class PyFSFileStorage(FileStorage):
    fileurl: str
    clean_dir: bool
    _size: int

    def __init__(
        self, fileurl: str, size: int | None = None, modified: datetime | None = None, clean_dir: bool = True
    ) -> None: ...
    def _get_fs(self, create_dir: bool = True) -> tuple[FS, str]: ...
    def open(self, mode: str = "rb") -> BufferedRandom | BufferedReader | BufferedWriter: ...
    def delete(self) -> bool: ...
    def initialize(self, size: int = 0) -> tuple[str, int, None]: ...
    def save(
        self,
        incoming_stream: _IOBase,
        size_limit: FileSizeLimit | None = None,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[str, int, str]: ...
    def update(
        self,
        incoming_stream: LimitedStream,
        seek: int = 0,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[int, str]: ...

def pyfs_storage_factory(
    fileinstance: FileInstance | None = None,
    default_location: str | None = None,
    default_storage_class: str | None = None,
    filestorage_class: type[PyFSFileStorage] = ...,
    fileurl: str | None = None,
    size: int | None = None,
    modified: datetime | None = None,
    clean_dir: bool = True,
) -> PyFSFileStorage: ...
