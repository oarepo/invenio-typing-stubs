# Written by rpte-stubs. Put changes into stubs.toml, not here. b3c4e556fb4bfb56
from _hashlib import HASH
from _io import BufferedReader
from collections.abc import Callable, Iterator
from io import IOBase
from typing import Any, BinaryIO

from flask.wrappers import Response
from invenio_db import db as db
from invenio_files_rest.models import Bucket, ObjectVersion

MIMETYPE_TEXTFILES: set[str]
MIMETYPE_WHITELIST: set[str]
MIMETYPE_PLAINTEXT: set[str]

def chunk_size_or_default(chunk_size: int | None) -> int: ...
def send_stream(
    stream: IOBase | BinaryIO,
    filename: str,
    size: int,
    mtime: float | None,
    mimetype: str | None = None,
    restricted: bool = True,
    as_attachment: bool = False,
    etag: str | None = None,
    content_md5: str | None = None,
    chunk_size: int | None = None,
    conditional: bool = True,
    trusted: bool = False,
) -> Response: ...
def content_disposition_filenames(filename: str) -> dict[str, str]: ...
def sanitize_mimetype(mimetype: str, filename: str | None = None) -> str: ...
def make_path(base_uri: str, path: str, filename: str, path_dimensions: int, split_length: int) -> str: ...
def compute_md5_checksum(stream: BufferedReader, **kwargs: Any) -> str: ...
def compute_checksum(
    stream: BufferedReader,
    algo: str,
    message_digest: HASH,
    chunk_size: int | None = None,
    progress_callback: Callable[[int, int], object] | None = None,
) -> str: ...
def populate_from_path(
    bucket: Bucket, source: str, checksum: bool = True, key_prefix: str = "", chunk_size: int | None = None
) -> Iterator[ObjectVersion]: ...
def create_file_streaming_redirect_response(obj: ObjectVersion) -> Response: ...
