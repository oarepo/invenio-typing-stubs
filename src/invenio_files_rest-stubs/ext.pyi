# Written by rpte-stubs. Put changes into stubs.toml, not here. 51e99cae8e8b821d
from collections.abc import Callable
from tempfile import SpooledTemporaryFile

from flask.app import Flask
from invenio_access.permissions import Permission
from invenio_files_rest.app import Flask as _Flask
from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.models import Bucket, MultipartObject, ObjectVersion
from invenio_files_rest.storage.base import FileStorage
from werkzeug.utils import cached_property
from werkzeug.wsgi import LimitedStream

from . import config as config
from .cli import files as files_cmd
from .errors import MultipartNoPart as MultipartNoPart, RESTUnprocessableEntity as RESTUnprocessableEntity
from .utils import (
    load_or_import_from_config as load_or_import_from_config,
    obj_or_import_string as obj_or_import_string,
)

class _FilesRESTState(object):
    app: _Flask

    def __init__(self, app: Flask) -> None: ...
    @cached_property
    def storage_factory(self) -> Callable[..., FileStorage]: ...
    @cached_property
    def permission_factory(self) -> Callable[[Bucket | MultipartObject | ObjectVersion | None, str], Permission]: ...
    @cached_property
    def file_size_limiters(self) -> Callable[[Bucket], list[FileSizeLimit]]: ...
    @cached_property
    def part_factories(
        self,
    ) -> list[Callable[[], tuple[int, int, SpooledTemporaryFile | LimitedStream, str | None, None, None]]]: ...
    @cached_property
    def upload_factories(
        self,
    ) -> list[Callable[[], tuple[SpooledTemporaryFile | LimitedStream, int, None, dict[str, str] | None]]]: ...
    def multipart_partfactory(
        self,
    ) -> tuple[int, int, SpooledTemporaryFile | LimitedStream, str | None, None, None]: ...
    def upload_factory(self) -> tuple[SpooledTemporaryFile | LimitedStream, int, None, dict[str, str] | None]: ...

class InvenioFilesREST(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
