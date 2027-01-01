# Written by rpte-stubs. Put changes into stubs.toml, not here. 36cc09acc879784c
from collections.abc import Callable, KeysView
from typing import Any

from flask.wrappers import Response
from invenio_files_rest.models import Bucket, ObjectVersion as ObjectVersion
from invenio_files_rest.views import ObjectResource as ObjectResource
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_records.errors import MissingModelError as MissingModelError
from invenio_records_files.api import FileObject, Record as _Record

def sorted_files_from_bucket(bucket: Bucket, keys: KeysView[str] | None = None) -> list[ObjectVersion]: ...
def record_file_factory(pid: PersistentIdentifier, record: Record, filename: str) -> FileObject | None: ...
def file_download_ui(
    pid: PersistentIdentifier,
    record: _Record,
    _record_file_factory: Callable[[PersistentIdentifier, _Record, str], FileObject | None] | None = None,
    **kwargs: Any,
) -> Response: ...
