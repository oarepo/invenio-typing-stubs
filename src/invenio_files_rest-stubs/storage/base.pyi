# Written by rpte-stubs. Put changes into stubs.toml, not here. f30b1cf32522fbd8
from _hashlib import HASH
from _io import BufferedRandom, BufferedReader, BufferedWriter, BytesIO as _BytesIO
from collections.abc import Callable
from datetime import datetime
from io import IOBase
from tempfile import SpooledTemporaryFile
from typing import Any

from flask.wrappers import Response
from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.storage.pyfs import PyFSFileStorage
from werkzeug.wsgi import LimitedStream

def check_sizelimit(size_limit: FileSizeLimit | None, bytes_written: int, total_size: int | None) -> None: ...
def check_size(bytes_written: int, total_size: int | None) -> None: ...

class FileStorage(object):
    _size: int | None
    _modified: int | None

    def __init__(self, size: int | None = None, modified: datetime | None = None) -> None: ...
    def open(self, mode: str | None = None) -> BufferedRandom | BufferedReader | BufferedWriter: ...
    def delete(self) -> bool: ...
    def initialize(self, size: int = 0) -> tuple[str, int, None]: ...
    def save(
        self,
        incoming_stream: BufferedReader | IOBase,
        size_limit: int | FileSizeLimit | None = None,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[str, int, str]: ...
    def update(
        self,
        incoming_stream: _BytesIO | SpooledTemporaryFile | LimitedStream,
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
        src: BufferedReader | IOBase,
        dst: BufferedRandom | BufferedWriter,
        size: int | None = None,
        size_limit: FileSizeLimit | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> tuple[int, str]: ...
