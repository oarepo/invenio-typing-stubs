# Written by rpte-stubs. Put changes into stubs.toml, not here. 556becc91ec4d13f
from _io import BufferedRandom, BufferedReader, BufferedWriter
from collections.abc import Callable, Generator
from datetime import datetime
from io import IOBase
from pathlib import Path

from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.models import FileInstance
from werkzeug.wsgi import LimitedStream

from .base import FileStorage

class FS:
    _root_directory: Path
    _writeable: bool

    def __init__(self, base_directory: str, writeable: bool = True, create: bool = True) -> None: ...
    def open(self, path: str, mode: str = "rb") -> BufferedRandom | BufferedReader | BufferedWriter: ...
    def exists(self, path: str) -> bool: ...
    def remove(self, path: str) -> None: ...
    def removedir(self, path: str) -> None: ...
    def walk(self, path: str) -> Generator[tuple[str, list[str], list[str]], None, None]: ...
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
        incoming_stream: BufferedReader | IOBase,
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
