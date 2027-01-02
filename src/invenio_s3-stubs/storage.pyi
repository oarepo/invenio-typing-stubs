# Written by rpte-stubs. Put changes into stubs.toml, not here. 09618fa4b4f7ab8b
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from invenio_files_rest.errors import StorageError as StorageError
from invenio_files_rest.storage import PyFSFileStorage as PyFSFileStorage, pyfs_storage_factory as pyfs_storage_factory
from s3fs.core import S3FileSystem
from werkzeug.wsgi import LimitedStream

from .helpers import redirect_stream as redirect_stream
from .multipart_client import MultipartS3File as MultipartS3File

def set_blocksize(
    f: Callable[..., tuple[str, int, None] | tuple[int, str] | tuple[str, None, None] | tuple[str, int, str]],
) -> Callable[..., tuple[str, int, None] | tuple[int, str] | tuple[str, None, None] | tuple[str, int, str]]: ...

class S3FSFileStorage(PyFSFileStorage):
    block_size: int
    _size: int

    def __init__(self, fileurl: str, **kwargs: Any) -> None: ...
    def _get_fs(self, *args: Any, **kwargs: Any) -> tuple[S3FileSystem, str]: ...
    def initialize(self, size: int = 0) -> tuple[str, int, None]: ...
    def delete(self) -> bool: ...
    def update(
        self,
        incoming_stream: LimitedStream,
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
    def copy(
        self, src: PyFSFileStorage, *args: Any, **kwargs: Any
    ) -> tuple[str, int, str] | tuple[str, None, None]: ...
    def save(self, *args: Any, **kwargs: Any) -> tuple[str, int, str]: ...
    def multipart_initialize_upload(self, parts: int, size: int, part_size: int) -> dict[str, str]: ...
    def multipart_file(self, upload_id: str | None = None) -> MultipartS3File: ...
    def multipart_set_content(
        self, part: int, stream: LimitedStream, content_length: int, **multipart_metadata: Any
    ) -> Any: ...
    def multipart_commit_upload(self, **multipart_metadata: int | str) -> str: ...
    def multipart_abort_upload(self, **multipart_metadata: int | str) -> None: ...
    def multipart_links(self, **multipart_metadata: int | str) -> dict[str, list[dict[str, int | str]]]: ...

def s3fs_storage_factory(**kwargs: Any) -> S3FSFileStorage: ...
