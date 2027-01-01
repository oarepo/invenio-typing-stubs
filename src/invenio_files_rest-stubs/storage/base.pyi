# Written by rpte-stubs. Put changes into stubs.toml, not here. 2ce63642012596c6
from _hashlib import HASH
from _io import BufferedReader, _BufferedIOBase, _IOBase
from collections.abc import Callable
from datetime import datetime
from typing import Any

from flask.wrappers import Response
from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.storage.pyfs import PyFSFileStorage
from invenio_i18n import gettext as _

from ..errors import (
    FileSizeError as FileSizeError,
    StorageError as StorageError,
    UnexpectedFileSizeError as UnexpectedFileSizeError,
)
from ..helpers import (
    chunk_size_or_default as chunk_size_or_default,
    compute_checksum as compute_checksum,
    send_stream as send_stream,
)

def check_sizelimit(size_limit: FileSizeLimit | None, bytes_written: int, total_size: int | None) -> None: ...
def check_size(bytes_written: int, total_size: int | None) -> None: ...

class FileStorage(object):
    _size: int | None
    _modified: int | None

    def __init__(self, size: int | None = None, modified: datetime | None = None) -> None: ...
    def open(self, mode: str | None = None) -> Any: ...
    def delete(self) -> bool: ...
    def initialize(self, size: int = 0) -> tuple[str, int, None]: ...
    def save(
        self,
        incoming_stream: Any,
        size_limit: Any | None = None,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[str, int, str]: ...
    def update(
        self,
        incoming_stream: Any,
        seek: int = 0,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[int, str]: ...
    def send_file(
        self,
        filename: str,
        mimetype: str | None = None,
        restricted: bool = True,
        checksum: str | None = None,
        trusted: bool = False,
        chunk_size: int | None = None,
        as_attachment: bool = False,
    ) -> Response: ...
    def checksum(
        self,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
        **kwargs: Any,
    ) -> str: ...
    def copy(
        self,
        src: PyFSFileStorage,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[str, int, str]: ...
    def _init_hash(self) -> tuple[str, HASH]: ...
    def _compute_checksum(
        self,
        stream: BufferedReader,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
        **kwargs: Any,
    ) -> str: ...
    def _write_stream(
        self,
        src: _IOBase,
        dst: _BufferedIOBase,
        size: int | None = None,
        size_limit: FileSizeLimit | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[int, str]: ...
